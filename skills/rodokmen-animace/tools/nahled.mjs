// Použití: node nahled.mjs <scena.html> <slozka> <čas1> [čas2 …] [--scena] – uloží snímky v daných sekundách videa (--scena: v čase scény bez pauz)
import { chromium } from 'playwright';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const scena = process.argv.includes('--scena');
const [html, slozka, ...casy] = process.argv.slice(2).filter(a => a !== '--scena');
const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on('pageerror', e => console.error('CHYBA:', e.message));
page.on('console', m => { if (m.type() === 'error') console.error('CHYBA:', m.text()); });
await page.goto(pathToFileURL(resolve(html)).href);
await page.waitForFunction(() => window.DELKA > 0);
for (const t of casy) {
  await page.evaluate(([x, s]) => (s ? window.seekScena : window.seek)(x), [Number(t), scena]);
  await page.screenshot({ path: `${slozka}/nahled_${t}.png` });
}
console.log('délka', await page.evaluate(() => window.DELKA));
await browser.close();
