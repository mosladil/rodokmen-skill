// Jen jedno sestavení webu v projektu najednou. Export i build přepisují stejná src/data a dist/, souběh by nechal web neúplný
// nebo nahrál napůl hotový. Zámek drží po celou dobu, i mezi jednotlivými kroky a při nahrávání.
//
//   node scripts/zamek.mjs <skript z package.json> [další…] [--volby pro poslední]
//
// Je v dočasné složce systému a po pádu nepřekáží: platí, jen dokud běží proces, který ho založil.
// Podle zamek.mjs z forku mplisek/rodokmen-skill (MIT), přepsáno na celý řetěz příkazů.
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync, realpathSync, rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const WEB = realpathSync.native(fileURLToPath(new URL("../", import.meta.url)));
const SOUBOR = join(tmpdir(), `rodokmen-web-${createHash("sha256").update(WEB).digest("hex").slice(0, 16)}.zamek`);

function bezi(pid) {
  try {
    process.kill(pid, 0);   // signál 0 nic neukončí, jen zjistí, že proces je
    return true;
  } catch (e) {
    return e.code === "EPERM";
  }
}

/** Kdo zámek drží, nebo null, když zbyl po ukončeném procesu. */
function drzitel() {
  try {
    const z = JSON.parse(readFileSync(SOUBOR, "utf8"));
    return bezi(z.pid) ? z : null;
  } catch {
    try {   // nedopsaný soubor: jiný proces ho právě zakládá, starší je zbytek po pádu
      return Date.now() - statSync(SOUBOR).mtimeMs < 10_000 ? { pid: "?", co: "sestavení", cas: "právě teď" } : null;
    } catch {
      return null;
    }
  }
}

/** Zamkne projekt do konce procesu. Uvnitř už zamčeného řetězu nic nedělá, při cizím zámku skončí s hláškou. */
export function zamkni(co) {
  if (process.env.RODOKMEN_ZAMEK === SOUBOR) return;
  for (let pokus = 0; pokus < 3; pokus++) {
    try {
      writeFileSync(SOUBOR, JSON.stringify({ pid: process.pid, co, cas: new Date().toLocaleTimeString("cs") }), { flag: "wx" });
      process.env.RODOKMEN_ZAMEK = SOUBOR;
      process.on("exit", () => rmSync(SOUBOR, { force: true }));
      for (const s of ["SIGINT", "SIGTERM"]) process.on(s, () => process.exit(1));
      return;
    } catch (e) {
      if (e.code !== "EEXIST") throw e;
      const z = drzitel();
      if (z) {
        console.error(`CHYBA: v tomto projektu už běží ${z.co} (od ${z.cas}, proces ${z.pid}). Počkej, až skončí, a spusť to znovu.`);
        process.exit(1);
      }
      rmSync(SOUBOR, { force: true });
    }
  }
  console.error(`CHYBA: zámek ${SOUBOR} nejde získat, spusť to znovu.`);
  process.exit(1);
}

if (process.argv[1] && realpathSync(process.argv[1]) === realpathSync(fileURLToPath(import.meta.url))) {
  const argv = process.argv.slice(2);
  const od = argv.findIndex((a) => a.startsWith("--"));
  const skripty = od < 0 ? argv : argv.slice(0, od), volby = od < 0 ? [] : argv.slice(od);
  zamkni(process.env.npm_lifecycle_event ? `npm run ${process.env.npm_lifecycle_event}` : skripty.join(" + "));
  skripty.forEach((s, i) => {
    const dal = i === skripty.length - 1 && volby.length ? ["--", ...volby] : [];
    const r = spawnSync("npm", ["run", s, ...dal], { cwd: WEB, stdio: "inherit", shell: process.platform === "win32" });
    if (r.status !== 0) process.exit(r.status ?? 1);
  });
}
