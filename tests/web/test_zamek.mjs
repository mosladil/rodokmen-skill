// Zámek sestavení (scripts/zamek.mjs): druhé sestavení se nepustí, uvnitř řetězu a po pádu nepřekáží.
import assert from "node:assert/strict";
import { spawn, spawnSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, mkdtempSync, readdirSync, realpathSync, rmSync, utimesSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const tmp = realpathSync(mkdtempSync(join(tmpdir(), "zamek_")));
try {
  mkdirSync(join(tmp, "web", "scripts"), { recursive: true }); mkdirSync(join(tmp, "t"));
  cpSync(new URL("../../skills/rodokmen/template/web/scripts/zamek.mjs", import.meta.url), join(tmp, "web", "scripts", "zamek.mjs"));
  writeFileSync(join(tmp, "web", "krok.mjs"), 'import { zamkni } from "./scripts/zamek.mjs"; zamkni("krok"); console.log("krok", ...process.argv.slice(2));');
  writeFileSync(join(tmp, "web", "package.json"), JSON.stringify({ type: "module", scripts: {
    krok: "node krok.mjs", chyba: 'node -e "process.exit(3)"', cekej: 'node -e "setTimeout(()=>{},4000)"' } }));
  const env = { ...process.env, TMPDIR: join(tmp, "t"), TEMP: join(tmp, "t"), TMP: join(tmp, "t") };
  delete env.RODOKMEN_ZAMEK;
  const opt = { cwd: join(tmp, "web"), env, encoding: "utf8" };
  const spust = (...a) => spawnSync(process.execPath, ["scripts/zamek.mjs", ...a], opt);
  const zamky = () => readdirSync(join(tmp, "t")).filter((f) => f.endsWith(".zamek"));

  let r = spust("krok", "krok", "--port", "5");
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stdout, /^krok$[\s\S]*^krok --port 5$/m);   // vnitřní krok zámek nezastaví, volby dostane jen poslední
  assert.deepEqual(zamky(), []);
  r = spust("chyba", "krok");
  assert.equal(r.status, 3); assert.doesNotMatch(r.stdout, /^krok$/m); assert.deepEqual(zamky(), []);

  const prvni = spawn(process.execPath, ["scripts/zamek.mjs", "cekej"], opt);
  while (!zamky().length) await new Promise((ok) => setTimeout(ok, 50));
  await new Promise((ok) => setTimeout(ok, 200));
  const druhy = spawnSync(process.execPath, ["krok.mjs"], opt);
  assert.equal(druhy.status, 1); assert.match(druhy.stderr, new RegExp(`už běží .*proces ${prvni.pid}`));
  assert.equal(zamky().length, 1);
  await new Promise((ok) => prvni.on("exit", ok));
  assert.equal(spawnSync(process.execPath, ["krok.mjs"], opt).status, 0);

  const soubor = join(tmp, "t", (() => { const p = spawnSync(process.execPath, ["-e", ""]).pid;
    spawnSync(process.execPath, ["--input-type=module", "-e", 'import { zamkni } from "./scripts/zamek.mjs"; zamkni("pád"); process.kill(process.pid, "SIGKILL");'], opt);
    return zamky()[0]; })());
  assert.ok(existsSync(soubor));                               // zbytek po pádu
  assert.equal(spust("krok").status, 0);
  writeFileSync(soubor, "");
  assert.equal(spust("krok").status, 1);                       // právě zakládaný
  utimesSync(soubor, new Date(Date.now() - 60_000), new Date(Date.now() - 60_000));
  assert.equal(spust("krok").status, 0);
  console.log("Zámek sestavení: OK");
} finally {
  rmSync(tmp, { recursive: true, force: true });
}
