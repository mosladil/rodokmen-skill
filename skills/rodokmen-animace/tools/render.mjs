// Použití: node render.mjs <scena.html> <vystup.mp4> [--audio vypravec.wav] [--fps 30] [--od s] [--do s]
import { chromium } from 'playwright';
import { spawn } from 'node:child_process';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const a = process.argv.slice(2);
const opt = (n, d) => { const i = a.indexOf(n); return i >= 0 ? a[i + 1] : d; };
const [html, out] = a;
if (!html || !out) { console.error('Použití: node render.mjs <scena.html> <vystup.mp4> [--audio x.wav] [--fps 30]'); process.exit(1); }
const fps = Number(opt('--fps', 30));
const audio = opt('--audio');

const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on('console', m => { if (m.type() === 'error') console.error('CHYBA:', m.text()); });
await page.goto(pathToFileURL(resolve(html)).href);
await page.waitForFunction(() => window.DELKA > 0);
const delka = await page.evaluate(() => window.DELKA);
const od = Number(opt('--od', 0)), doo = Number(opt('--do', delka));

const args = ['-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-'];
if (audio) args.push('-ss', String(od), '-i', audio);
else args.push('-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono');
args.push('-af', 'apad', '-shortest', '-c:a', 'aac', '-b:a', '160k');
args.push('-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out);
const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'ignore', 'inherit'] });

const n = Math.round((doo - od) * fps);
for (let i = 0; i < n; i++) {
  await page.evaluate(t => window.seek(t), od + i / fps);
  const png = await page.screenshot({ type: 'png' });
  if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r));
  if (i % (fps * 5) === 0) process.stderr.write(`${(od + i / fps).toFixed(0)} s / ${doo} s\n`);
}
ff.stdin.end();
await new Promise(r => ff.on('close', r));
await browser.close();
console.log(`${out}: ${(doo - od).toFixed(1)} s, ${n} snímků`);
