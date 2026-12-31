// Test procházky životem (/zivot/<osoba>/). Vymyšlené osoby.
// Z kořene repozitáře:  node tests/zivot/test_zivot.mjs
import { krokyZivota, udalostiZFaktu, zkrat, bezCitaci, odstupText } from '../../skills/rodokmen/template/web/src/lib/zivot.js';
import { rozmeryJpeg } from '../../skills/rodokmen/template/web/src/lib/rozmery.js';
let chyby = 0;
const ma = (nazev, ok, detail = '') => { if (!ok) chyby++; console.log((ok ? 'OK   ' : 'CHYBA ') + nazev + (ok ? '' : '\n    ' + JSON.stringify(detail))); };
const e = (rok, stitek, text, x = {}) => ({ rok, stitek, text, zapis: null, datum: null, vek: null, pribuzny: false, ...x });
const osa = [e(1700, 'narození', 'asi 1700 (podle věku při úmrtí)'), e(1725, 'sňatek', 'Svatba', { zapis: 's', datum: '3. 2. 1725', vek: { let: 25, asi: true } }),
  e(1726, 'křest dítěte', 'Křest Anny', { zapis: 'd', pribuzny: true }), e(1727, 'křest', 'Křest cizí', {}), e(1730, 'křest v příbuzenstvu', 'x', { pribuzny: true }),
  e(1750, 'svatba dítěte', 'Svatba Anny', { zapis: 'v', pribuzny: true }), e(1760, 'úmrtí', 'před 5. 6. 1760', { vek: { let: 60, asi: true } })];
const zapisy = { s: { summary: 'Fara Lhota, kniha oddaných, s. 5: 3. 2. 1725 se oženil Jan.', img: true }, d: { summary: 'Křest Anny z Lhoty.' }, v: { summary: 'Anna, dcera zemřelého Jana Nováka.' } };
const mista = [{ y: 1725, t: 'marriage', nazev: 'Mýto', slug: 'myto', lat: 1, lon: 2 }, { y: 1726, t: 'residence', nazev: 'Plzeň', slug: 'plzen', lat: 1, lon: 1 }, { y: 1726, t: 'residence', nazev: 'Lhota', slug: 'lhota', lat: 1, lon: 3 }];
const k = krokyZivota({ osa, fakta: ['1740 sedlák ve Lhotě č. 5', '1741 se mu narodil syn', '1770 bydlel v Mýtě'], jmeno: 'Jan', zapisy, mista, svet: [{ rok: 1742, text: 'Prusové' }, { rok: 1760, text: 'po smrti' }] });
ma('pořadí a výběr kroků: bez cizích křtů, příbuzenstva a svatby po smrti rodiče', k.map((x) => x.rok).join() === '1700,1725,1726,1740,1760', k);
ma('přibližný rok se přizná a citace zmizí', k[0].rokText === 'asi 1700' && k[0].text === 'Podle věku při úmrtí' && k.at(-1).rokText === 'před 1760', k);
ma('shrnutí bez názvu knihy, s výřezem a věkem', k[1].text === '3. 2. 1725 se oženil Jan.' && k[1].obr && k[1].vek === 25 && k[1].asi, k[1]);
ma('místo podle druhu události; bydliště jen když je v textu', k[1].misto?.slug === 'myto' && k[2].misto?.slug === 'lhota' && k[0].misto === null, k);
ma('dobové události patří mezi správné kroky, po smrti žádné', k[3].svet[0]?.rok === 1742 && k.at(-1).svet.length === 0, k);
ma('odstup let', k[1].odstup === 25 && odstupText(1) === 'o rok později' && odstupText(3) === 'o 3 roky později' && odstupText(25) === 'o 25 let později' && odstupText(0) === '');
ma('ženský rod', krokyZivota({ osa: [e(1700, 'narození', 'asi 1700 (1725 25 let)'), e(1725, 'sňatek', 'x'), e(1760, 'úmrtí', 'x')], sex: 'F' }).map((x) => x.nadpis).join() === 'Narodila se,Svatba,Zemřela');
ma('rozmezí roků zůstane celé', krokyZivota({ osa: [e(1700, 'narození', 'asi 1700–1703 (podle věku)'), osa[1], osa[6]] })[0].rokText === 'asi 1700–1703');
ma('svatba rodičů a křest jmenovce nejsou jeho kroky', krokyZivota({ osa: [e(1690, 'sňatek', 'rodiče'), ...osa], narozeni: { rok: 1700, asi: false }, jmeno: 'Jan', zapisy }).every((x) => x.rok >= 1700));
ma('méně než tři kroky = žádná stránka', krokyZivota({ osa: osa.slice(0, 2) }).length === 0);
ma('víc let u jednoho údaje zůstane pohromadě', udalostiZFaktu(['1716, 1718 a 1720 podruh'])[0].text === 'Podruh (1716, 1718 a 1720)');
ma('události z faktů: jen datovaná práce a bydlení', udalostiZFaktu(['3. 9. 1912 odešel z Lhoty', 'povolání: kovář (1900)', '1900–1905 sedlák', '1901 kmotr u Nováků']).map((x) => x.klic).join() === '19120903,19000000');
const dlouhy = zkrat(`Jan se oženil s Annou. ${'Svědci byli sedláci ze vsi. '.repeat(20)}`);
ma('dlouhé shrnutí končí celou větou', dlouhy.length <= 300 && dlouhy.endsWith('.'), dlouhy);
ma('citace v závorce', bezCitaci('oženil se (úmrtní zápis, s. 5) v Mýtě (u Rokycan)') === 'oženil se v Mýtě (u Rokycan)');
ma('rozměry JPEG', JSON.stringify(rozmeryJpeg(Buffer.from([0xff, 0xd8, 0xff, 0xe0, 0, 4, 0, 0, 0xff, 0xc0, 0, 11, 8, 0, 100, 0, 200, 1, 1, 0x11, 0]))) === '{"v":100,"s":200}' && rozmeryJpeg(Buffer.from('nic nic')) === null);
if (chyby) process.exit(1);
