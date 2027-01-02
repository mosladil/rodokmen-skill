# Rodinný web – stavba, nastavení, zveřejnění

Web je statický (Astro + vyhledávání Pagefind), data bere z `data/` přes `tools/export_web.py`.
Stránky: úvod (lákadlo, statistiky, zajímavosti, mapa, rody, vějíř), příběh, zajímavosti, rody, stránka rodu,
mapa (OpenStreetMap), Místa a stránka každé obce (okolí, kdo tu žil, události, domy předků na mapě stabilního katastru s posuvníkem tehdy/dnes), Doby a události (co se dělo v českých zemích a kdo z rodiny to zažil, texty v `web/src/lib/doby.json`), Kalendář (výročí podle dne), Místa (schéma obcí s rody, oblouky z místa narození do místa sňatku a časovou osou po desetiletích; z webu Matrika), vějíř přes celou obrazovku s hledáním, seznam předků, zápisy (s výřezem, rámečkem, přepisem
a překladem), stránka osoby (s mapkou a výletem po stopách, když známe aspoň dvě místa jejího života), rodiny, „Co hledáme“, výzkumný deník, hledání.

## Příkazy (ve složce `web/`)
| příkaz | co dělá |
|---|---|
| `npm install` | jednou na začátku (stáhne knihovny, ~1 minuta) |
| `npm run data` | převede data do webu (vždy po změně dat; `scripts/data.mjs` si sám najde funkční Python 3) |
| `npm run build` | sestaví web do `dist/`; druhé sestavení nebo nasazení téhož projektu naráz se nespustí, počkej na první |
| `npm run nahled` | data + build + náhled na http://localhost:4321 (Ctrl+C ukončí) |
| `npm run dev` | vývojový režim při úpravách vzhledu |
| `npm run nasadit-cloudflare` | data + build + nahrání na Cloudflare (výchozí) + kontrola |
| `npm run nasadit` | data + build + nahrání na Netlify + kontrola |
| `npm run pripravit-apache` | data + build + brána `dist/.htaccess` pro běžný hosting s Apache (nahrání přes FTP dělá uživatel) |
| `npm run overit` | kontrola nasazeného webu bez přihlášení (rodinná otázka × ochrana týmu Netlify / stránka Cloudflare); jinde `-- --url https://…` |

Náhled spouštěj na pozadí a uživateli pošli odkaz. Vzhled si ověř sám (snímek obrazovky přes prohlížeč, je-li k dispozici).

## `data/web.json`
```json
{
 "nazev": "Rodokmen Novákových",
 "popis": "Popis pro vyhledávače a sdílení (web je ale noindex).",
 "zapati": "Dohledáno v digitalizovaných matrikách SOA Zámrsk (portál ARON)",
 "kontakt": {"jmeno": "Petrovi", "email": "petr@example.cz"},
 "prihlaseni": {"uvod": "Tenhle web je jen pro rodinu.", "otazka": "Jak se jmenoval pes u babičky v Holicích?", "odpoved": "Alík"},
 "uvod": {"nadpis": "Lákavý nadpis", "odstavce": ["2–3 věty, které chytí"], "foto": "klic_obrazku_ve_vyrezech", "foto_popis": "…"},
 "pribeh": {"menu": "Příběh Nováků", "rod": 8, "tlacitko": "Přečíst příběh Nováků"}
}
```
- **Strom (`/strom/`):** Vývod (předci vybrané osoby, 3–6 generací podle šířky okna; karty mají pevnou šířku, na mobilu se
  plátno posouvá) a Rozrod (známí potomci s partnery, 5 generací); kliknutí na osobu strom „přelistuje“, druhé kliknutí otevře
  její stránku, adresa `#vyvod/<slug>` / `#rozrod/<slug>`. Rozrod bere rodiny předků, jednoznačné sourozence ze `SIDE` a další
  osoby a svazky z `data/rodiny.json` (`data.md`); koho nejde bezpečně zařadit, vypíše pod stromem.
- **Žijící jen na webu u sebe:** `"zijici_lokalne": true` ve `web.json` ukáže žijící lidi ve všech přehledech (Jména, Kalendář,
  Časová osa, Statistiky, Doby, Místa, Osm rodů) a nahoře žlutý pruh „Místní náhled“. Platí jen pro `npm run data` u uživatele:
  nasazení (`nasadit`, `nasadit-cloudflare`, `pripravit-apache`, `deploy-caprover` volají `data -- --nasazeni`) žijící vždy
  vynechá, ať je přepínač jakkoli. Bez přepínačů má žijící na své stránce a u příbuzných jen jméno a rok narození; údaje, poznámka,
  zápisy a dokumenty se do webu vůbec nedostanou. Neplatí to pro volné texty (příběhy, kronika, zajímavosti): ty projdi sám. Kdo je žijící: poznámka „Žijící…“, nebo bez úmrtí a narozen v posledních 110 letech
  (`zije` v `tools/export_web.py`); u předků bez zapsaného úmrtí se zeptej, jestli žijí, a doplň poznámku,
  nebo „† datum neznámé“ (`npm run data` je vypíše).
- **Žijící i na nasazeném webu:** `"zijici_na_webu": true` jen na výslovné přání majitele a jen u webu s přihlášením (bez něj ho
  export ignoruje). Předtím řekni, koho se to týká; o žijících dál jen základní údaje. Obě volby jsou bez zápisu vypnuté a platí
  i pro vyprávění žijících (`vypraveni.md`): bez bydliště, přesných dat, zdraví, vyznání a politiky.
- **Více rodokmenů v rodině** (třeba tatínkův a maminčin): každý zůstává vlastní projekt a web, propojí je seznam
  pod názvem webu. Stejný seznam dej do `web.json` všech projektů: `"rodokmeny": [{"nazev": "Rodokmen Dvořákových",
  "popis": "Předci Jany", "adresa": "https://dvorakovi.example.cz"}, …]`, vlastní web se pozná sám (doména nebo `nazev`).
  Nespuštěný web nech bez `adresa`, zatím se neukáže. Heslo má každý web svoje.
- **Fotka u názvu webu a v přepínači:** `"avatar": "avatar_jana"` ve `web.json` i u položek `rodokmeny`, soubor `vyrezy/avatar_jana.jpg`
  (čtvercový výřez obličeje, asi 240 px, v každém projektu). Jinak portrét výchozí osoby (`portret`), jinak vějíř.
- `kontakt.jmeno` je ve 3. pádě („Napište Petrovi na …“).
- **Přihlášení:** otázka, na kterou zná odpověď jen rodina (ne snadno dohledatelná na sociálních sítích).
  Odpověď se porovnává bez diakritiky a velkých písmen a musí obsahovat písmena nebo číslice z latinky (azbuka
  a samotné symboly nejdou). Na serveru i v cookie prohlížeče je jen její otisk (SHA-256),
  samotná odpověď se nikam neukládá. Krátkou nebo běžnou odpověď (jméno, obec) ale jde z otisku uhádnout zkoušením,
  proto ať ji uživatel nepoužívá jako heslo jinde. Bez odpovědi nasazení (`npm run nasadit-cloudflare`, `nasadit`, `deploy-caprover`)
  skončí chybou; otevřený web jen výslovně přes `"otevreny": true` v `prihlaseni`.
  Je to lehká ochrana proti náhodným návštěvníkům, ne bankovní zabezpečení – citlivé věci na web nepatří.
- **Úvodní stránka** se skládá z dat při každém sestavení: vedle textu `uvod` jména po otci s roky (vedou do Cesty časem), rody
  čtyř prarodičů, čtyři krátké příběhy (střídají se podle dne), vějíř s počty, nejstarším předkem a novinkami a mapa okolí domova. Nejstaršího předka ani počty proto
  do `uvod` nepiš, zastarají. Piš jeden odstavec, další by byly schované pod „Číst dál“; co je o jiném rodu, patří na jeho kartu. Nepovinně: `"pribehy_na_uvodu": ["mlyn"]` (slugy příběhů, které tam mají být
  vždy) a `zajimavosti_na_uvodu` (vlastní karty, bez nich tam zajímavosti nejsou).
- `uvod.foto` (nepovinná, pod textem) = klíč obrázku ve `vyrezy/` (ulož přes `vyrez.py`), `foto_odkaz` = kam vede, jinak na hlavní příběh.
- `pribeh`: `menu` a `tlacitko` pojmenuj podle hlavního rodu („Příběh Novákových“), `rod` = číslo rodu (8–15).
- **Karty rodů** (rody 8, 10, 12 a 14, úvod a vršek stránky Příběhy): jedna až dvě věty z `"uvod": {"rody": {"10": "…"}}`, jinak perex příběhu
  nebo popis z `LINES`. Příběh celého rodu označ v `dalsi_pribehy` `"o_rodu": true`, bez něj karta vede na stránku rodu. Má-li příběh vlastní
  adresu: `"pribehy_rodu": [{"rod": 12, "odkaz": "/pribehy/homolkovi/", "nazev": "Příběh Homolků", "perex": "jedna věta"}]`.
- **Další příběhy** s vlastní stránkou: text `data/pribeh_<slug>.md` (hlavička jako `pribeh.md`) a ve `web.json`
  `"dalsi_pribehy": [{"soubor": "pribeh_mlyn.md", "slug": "mlyn", "menu": "Mlýn", "rod": 10}]` (`rod` nepovinný).
- **Příběhy** v menu = rozcestník `/pribehy/`. Mají-li příběhy v hlavičce `doba`, jdou za sebou podle ní, jinak podle rodů (karta
  za každý rod: jeho příběh, nebo „příběh se teprve píše“). V témže pořadí vedou odkazy na předchozí a další příběh. Hlavní příběh (`pribeh.md`) má stránku `/pribehy/<rod>/`
  (např. `/pribehy/novakovi/`). Seznam příběhů je v `src/lib/stories.js`; stránka rodu má tlačítko na svůj příběh.
  Bez vyplněného `uvod` ukáže úvodní stránka aspoň název a `lead` příběhu. Viz `pribehy.md`.
- Šablona `web.json` je prázdná – název nastav hned, jak znáš příjmení výchozí osoby (`kontrola.py` hlásí zbytky ukázky).
- `citlive_schvaleno`: seznam úryvků textu, které uživatel na webu schválil (např. `["oběsil se ve stodole"]`) –
  `kontrola.py` je pak nehlásí jako `CITLIVÉ`. Úryvek musí obsahovat hlášené slovo; když se text změní, hlásí se znovu.
- `mapa_bez_obce_schvaleno`: čísla doložených předků, u kterých obec v zápisu nejde určit (nečitelná, zaniklá) –
  `kontrola.py` je pak nehlásí mezi předky bez obce na mapě, např. `[370, 586]`.
- `mapa_daleko_schvaleno`: `kontrola.py` hlásí obec přes 40 km od ostatních obcí předka i jeho nejbližší rodiny (bývá to jiná
  ves stejného jména, kniha nebo příjmení). Ověř ji v zápisu; když tam opravdu žil, zapiš `["72 Olomouc"]`.
- `mapa_fary`: mapa ukazuje jen obce, kde osoba sama žila (ne panství, okres, kraj). S `true` přidá i obce uvedené jako „fara …“ (kde byl křest nebo
  sňatek).

## Zveřejnění na Cloudflare (výchozí, zdarma)
Nasazování i přenos jsou zdarma bez limitu; brána běží před každým souborem a to se počítá do 100 000 požadavků denně
(stránka webu je asi 20–40 požadavků → tisíce zobrazení denně; po vyčerpání vrací web do půlnoci UTC chybu 429).
1. **Účet:** nemá-li uživatel účet Cloudflare, ať si ho **nejdřív** založí na dash.cloudflare.com (zdarma, stačí e-mail)
   a potvrdí e-mail z pošty – registrace se do dvou minut přihlášení nevejde. Až je v dashboardu přihlášený, pokračuj.
2. **Přihlášení:** spusť sám na pozadí `cd web && npx -y wrangler@4 login` – otevře prohlížeč. Řekni uživateli:
   „Otevře se stránka Cloudflare – klikni na **Allow**, máš na to asi 2 minuty.“ Ověření: `npx -y wrangler@4 whoami`.
   - **„Application authorization failed / Authentication error, please login“:** prohlížeč není u Cloudflare přihlášený
     (typicky hned po registraci, nebo jiné okno/anonymní okno). „Retry authorization“ nepomůže, když login mezitím
     vypršel. Ať se uživatel v tom prohlížeči přihlásí na dash.cloudflare.com, pak spusť `wrangler login` znovu
     (nový odkaz). Odkaz bez otevření prohlížeče: `npx -y wrangler@4 login --browser=false`.
   - „Timed out waiting for authorization code“ = vypršely 2 minuty, spusť login znovu.
3. **Adresa webu:** web poběží na `https://rodokmen.<název>.workers.dev` (`rodokmen` = název webu na účtu, `<název>` =
   subdoména účtu). Vymysli 2–3 názvy podle rodu (malá písmena
   bez diakritiky, pomlčky: `novakovi`, `novakovi-holice`, `rod-novaku`), ověř je
   `cd web && node scripts/nasadit_cloudflare.mjs --volno novakovi novakovi-holice rod-novaku` (ptá se DNS Cloudflare,
   adresu tím „nevyplašíš“) a uživateli nabídni jen volné. Vybraný zapiš do `data/web.json` jako
   `"cloudflare": {"nazev": "novakovi"}`. Název je subdoména celého účtu Cloudflare (založí se při prvním nasazení,
   změnit jde jen v administraci); kdyby byl přece obsazený, nasazení zkusí variantu s číslem a řekne ji.
   **Má-li uživatel účet Cloudflare už dřív**, použije se jeho stávající subdoména a název z `web.json` se nepoužije –
   adresu pak řekne až nasazení. Subdoména je na účtu jen jedna a přes API ji změnit nejde (jen v administraci).
   **Druhý rodokmen na stejném účtu** potřebuje jiný název webu, jinak by první web přepsal: zeptej se na něj (např.
   `rodokmen-dvorakovi`), zapiš `"cloudflare": {"web": "rodokmen-dvorakovi"}` a ukaž celou adresu
   `https://rodokmen-dvorakovi.<subdoména>.workers.dev`. Nasazení to samo hlídá: když web s tím názvem na účtu už je
   a z téhle složky se ještě nenasazoval, skončí s radou (tentýž projekt z jiného počítače: `node scripts/nasadit_cloudflare.mjs --prepsat`).
   **Vlastní adresa** (`rodokmen.novakovi.cz`): doména musí být na témž účtu Cloudflare. Zapiš `"cloudflare": {"web": "rodokmen-novakovi",
   "domena": "rodokmen.novakovi.cz"}`; web pak běží jen na ní, `workers.dev` se vypne. Adresu a certifikát založí nasazení samo.
4. **Nasazení:** `cd web && npm run nasadit-cloudflare` (spusť sám). Vypíše adresu a sám spustí kontrolu
   `scripts/overit.mjs`. U nové adresy kontrola počká, až se rozšíří (pár minut); když ji počítač ještě nezná, řekne to
   a skončí bez chyby – pak ověř později `npm run overit`. Do té doby adresu v prohlížeči neotvírej: počítač nebo
   router by si zapamatoval, že neexistuje, a až 30 minut by ji neviděl (jinde, třeba v telefonu na mobilních datech,
   web už jede). Řekni to uživateli, ať se nelekne.
5. Ověř i sám v anonymním okně: rodinná otázka, po správné odpovědi web.
   Bránu (`web/cloudflare/worker.js`) a `web/wrangler.jsonc` vyrábí export – ručně neupravovat. Brána musí běžet
   před každým souborem (`run_worker_first`), jinak by šly stránky a fotky stáhnout bez přihlášení.
Další aktualizace = jen `npm run nasadit-cloudflare`.

**Pasti:**
- „You need to verify your email address to use Workers“ (403) u nového účtu: Cloudflare chce ověřený e-mail – ověření
  v dashboardu (pruh nahoře / My Profile), potvrdit odkaz v poště, nasadit znovu (subdoména už zůstane založená).
- Safari s blokátorem obsahu ukáže místo ověřovací stránky Cloudflare prázdnou stránku 403 – zkus jiný prohlížeč
  (kontrola to pozná).
- Nepoužívej `wrangler pages project create/deploy` ani „Import a repository“ v administraci – založí jiný typ projektu,
  případně sám přepíše `astro.config`/`package.json`. Nasazuj jen přes `npm run nasadit-cloudflare`.
- V cloudovém prostředí (claude.ai), kde se přihlášení přes prohlížeč nevrátí do terminálu, použij Netlify (`login --request`).

## Zveřejnění na Netlify (druhá možnost)
Pro uživatele, kteří už web na Netlify mají. Bezplatný účet vystačí jen na asi 20 nasazení měsíčně (viz kredity níže).
1. Uživatel si založí účet na netlify.com (stačí přihlášení přes Google/GitHub) – udělá sám.
2. Přihlášení CLI (otevře prohlížeč) – dej uživateli: `! cd web && npx -y netlify-cli@latest login`.
   Když `!` nejde (cloudové prostředí): `npx -y netlify-cli@latest login --request "Rodokmen"` vypíše odkaz a číslo
   lístku – uživatel odkaz otevře a schválí, pak `npx -y netlify-cli@latest login --check <lístek>`.
3. Založení webu a propojení složky (interaktivní, jednou) – dej uživateli:
   `! cd web && npx -y netlify-cli@latest sites:create` (zvolí tým a název → adresa `https://<název>.netlify.app`),
   případně `npx netlify-cli link`, pokud web už existuje. Je-li uživatel už přihlášený, jde web založit i bez dotazů
   (můžeš spustit sám): `cd web && npx -y netlify-cli@latest sites:create --name <název> --account-slug <tým>`.
   **Windows:** když `!` běží ve Windows PowerShellu 5.1 (`&&` tam nefunguje a `npx` blokuje Execution Policy), ať uživatel
   otevře PowerShell 7 nebo Příkazový řádek, přejde do složky `web` a spustí `npx -y netlify-cli@latest login` (a `sites:create`).
   **Nový web bývá „Private“ (ochrana týmu)** – rodina by místo rodinné otázky viděla přihlášení k Netlify a majitel to
   nepozná (je přihlášený). Řekni to uživateli předem; kontrola po nasazení (krok 4) ji pozná. Vypni ji se souhlasem uživatele:
   `npx -y netlify-cli@latest api updateSite --data '{"site_id":"<siteId z web/.netlify/state.json>","body":{"sso_login":false}}'`
   (v administraci: Project configuration → Access & security → Visitor access → Project visibility → Edit visibility → Public).
4. Nasazení: `cd web && npm run nasadit` (můžeš spustit sám; vypíše adresu webu). Na konci se sama spustí kontrola
   `scripts/overit.mjs` (ručně `npm run overit`): otevře web bez přihlášení a pozná rodinnou otázku, ochranu týmu Netlify
   (vypíše, jak ji vypnout) i web bez brány. Skončí-li chybou, oprav to a spusť `npm run overit` znovu.
5. Ověř i sám: otevři adresu **v anonymním okně** → rodinná otázka, po správné odpovědi web.
   Přihlášení zajišťuje Netlify Edge Function `web/netlify/edge-functions/brana.js` (generuje ji export).
Další aktualizace = jen `npm run nasadit`. Vlastní doménu lze nastavit v administraci Netlify.

**Kredity Netlify (bezplatný účet):** 300 kreditů měsíčně, nepřevádějí se. Každé nasazení stojí 15 (nepovedené nic),
1 GB přenosu 20 → asi 20 nasazení měsíčně, nebo méně, když rodina stahuje velké výřezy ze `zdroje/`. Po vyčerpání
Netlify nasazování pozastaví a `npm run nasadit` skončí „Forbidden“ – to jsou vyčerpané kredity, ne chyba webu
(stav kreditů je v administraci Netlify). Proto nasazuj na pokyn uživatele nebo jednou na konci sezení, mezitím jen
náhled. Řekni to uživateli hned při prvním zveřejnění.

**Pozor:** „Netlify Drop“ (přetažení složky v prohlížeči) neumí Edge Functions → web by byl bez přihlášení. Nepoužívat.

## Co je nového, Čtení písma, Procházka životem, Cesta časem
- **Co je nového** (`/novinky/`, pět nejnovějších na úvodu): z `data/novinky.md`; bez zpráv stránka v menu není. Po každém kole
  s nálezem přidej 1–2 zprávy: `python3 -I tools/novinky.py pridej --nadpis "…" --text "…" --zapisy klic1,klic2`. Piš, co se rodina
  dozvěděla, 1–3 věty bez žargonu, u nejistého to řekni. Obrázek je výřez prvního zápisu, který ho má. Kontrola: `novinky.py kontrola`.
- **Čtení písma** (`/pismo/`): cvičení se vybírá samo (z každého století nejvýš dva kratší zápisy s výřezem a přepisem). Slova
  k vysvětlení jsou v `web/src/lib/slovnicek.json`; `t` je vzor ve **zjednodušeném pravopisu** (`pismo.js` → `zjednodus`: w→v, y→i, j→i,
  cz→c, rz→r, bez háčků a zdvojených písmen), jinak nikdy nezabere. Hlídá to `tests/pismo`.
- **Cesta časem** (`/cesta/`): od výchozí osoby po jedné větvi k nejstaršímu předkovi. Vzniká sama; text kroku je začátek
  vyprávění z `data/vypraveni.md` (celé věty do 280 znaků), proto ať první věty obstojí samy.
- **Co ještě najít** (`/co-najit/`): seznam z `tools/co_najit.py`, nahoře nejisté vazby z `tools/vazby.py`, obnoví ho každé `npm run data`.
- **Procházka životem** (`/zivot/<osoba>/`): vzniká sama z osy života, datovaných faktů o práci a bydlení a míst; jen s aspoň třemi
  kroky a ne u žijících. Chybný krok oprav v datech (fakt s rokem na začátku, shrnutí zápisu), ne na stránce.
- **Menu** a přepínače pohledů jsou v `web/src/lib/menu.js`.

## Stránky Kronika rodu a Žádosti (volitelné)
- **Kronika rodu** (`/kronika/`): vykreslí `data/kronika.md`; v menu jen když soubor má obsah. Co do kroniky patří:
  `reference/pribehy.md` → Kronika.
- **Žádosti** (`/zadosti/`): plán, závislosti a karty žádostí z `data/zadosti.md`; jen při `web.json` →
  `"zadosti_na_webu": true` (výchozí vypnuto). Formát a co na web nejde: `reference/zadosti.md`.

## Stránka Domy předků (volitelná)
`/domy/` (mapa a seznam) a `/dum/<obec>-<čp>/` (kdo tu žil, časová osa domu, zápisy). Dům je číslo popisné, ke kterému se
v textech faktů osob nebo v zápisech váží **aspoň 3 předci**. Čísla se čtou z textů ve tvaru „Holice čp. 112“, „Holice č. 112“,
„Dolní Roveň (mlýn) č. 7“ – před číslem musí stát název obce z `data/mista.json` (tedy obec, která je na mapě webu;
rozpoznává ji výraz `re`, jinak název místa). Zapisuj proto adresy ve faktech jednotně: `* 1893 Holice čp. 41`.
Polohou domu je střed obce (přesnou polohu domu neznáme). Žijící osoby se do domů nepočítají (stejné pravidlo jako
u stránky Jména). `tools/export_domy.py` (volá ho `export_web.py`) vždy zapíše `web/src/data/domy.json`; **není-li žádný
dům s 3 předky, stránky Domy se nevygenerují a položka v menu chybí**.

## Náhled v Claude desktop
Projekt má `.claude/launch.json` – náhled webu v Claude desktop spustí `npm --prefix web run dev` (port 4321). Data se
předtím musí vyexportovat (`cd web && npm run data`). Když náhled nenaběhne (třeba na Windows, kde je `npm` jako `npm.cmd`),
zkus v `launch.json` `"runtimeExecutable": "node"` a `"runtimeArgs": ["web/node_modules/astro/bin/astro.mjs", "dev", "--root", "web"]`
(Astro 7 má spouštěč `astro.mjs`, ne `astro.js`). Server běží jen na tomto počítači – nepřidávej `--host`.

## Vlastní server (pokročilé)
- **Běžný hosting s Apache** (webhosting přes FTP/SFTP, NAS Synology Web Station): `cd web && npm run pripravit-apache`
  sestaví web a do `dist/` přidá bránu `.htaccess` (rodinná otázka jako na Cloudflare). Uživatel nahraje **celý obsah
  `dist/` i se skrytým `.htaccess`** do kořene domény nebo subdomény (ne do podsložky); v některých FTP programech je
  potřeba zapnout zobrazení skrytých souborů. Brána potřebuje `mod_rewrite` a povolený `.htaccess` – bez nich hosting
  vrátí chybu 500, web otevřený nebude. **Po každém nahrání** spusť `npm run overit -- --url https://…`: když hosting
  `.htaccess` ignoruje, je web otevřený všem a kontrola to ohlásí. Jiný server bez Apache (statický hosting bez
  `.htaccess`, nginx bez Dockeru) bránu nemá – web se žijícími tam nenahrávej; nabídni Cloudflare, Netlify nebo Docker.
- Docker: `web/Dockerfile` (build Astro → nginx s `nginx.conf` z `nginx.sablona.conf`). Před buildem image vždy `npm run data`.
  Bez Node.js na počítači: `python3 -I tools/export_web.py --nasazeni`, pak `docker build` ve `web/` (Astro se sestaví v image).
- Přestavba nechává na disku starý image bez tagu (stovky MB). Po `docker build` smaž jen starý image tohoto webu:
  ```
  OLD=$(docker images -q rodokmen-web:latest); docker build -t rodokmen-web .
  docker rm -f rodokmen-web; docker run -d --name rodokmen-web --restart unless-stopped -p 8080:80 rodokmen-web
  [ -n "$OLD" ] && [ "$OLD" != "$(docker images -q rodokmen-web:latest)" ] && docker image rm "$OLD"
  ```
  `docker system/image/builder prune` nepoužívej – platí pro celý server a smaže i věci jiných projektů.
- Web počítá s během v kořeni domény (odkazy, cookie přihlášení i hledání od `/`) – za reverse proxy mu dej
  subdoménu (`rodokmen.server.cz`), ne podadresář (`server.cz/rodokmen/`).
- **Jen přes https** (reverse proxy s Let's Encrypt, DSM, CapRover to umí): přihlašovací stránka počítá otisk odpovědi
  v prohlížeči a ten to přes obyčejné http (mimo localhost) nedovolí – přihlášení by nefungovalo.
- CapRover: `npm run deploy-caprover` (vyžaduje nainstalovaný a přihlášený `caprover` CLI).

## Úpravy vzhledu
Styly `web/src/styles/global.css` (barvy v `:root`), rozložení `web/src/layouts/Base.astro`, stránky `web/src/pages/`.
Barvy rodů jsou v `tools/export_web.py` (`LINE_COLORS`) a `tools/fan_chart.py` (`BASE`). Upravuj jen na přání uživatele
a po úpravě zkontroluj web na mobilu i počítači.

## Vějíř jako plakát
`python3 -I tools/fan_chart.py vystupy/` → SVG a HTML (a PNG, je-li nainstalovaný Google Chrome, na Windows i Microsoft Edge) k tisku.

## Aktualizace staršího projektu
Znovu spusť `python3 -I SKILL_DIR/tools/novy_projekt.py <složka projektu>`. Data (`data/`, výřezy) zůstanou. Projekt má
v `.skill_sablona/` kopii šablony `web/` a `tools/`, ze které vznikl (commitovat s projektem), a skript podle ní rozhodne
o každém souboru a vypíše seznam:
- **Přepsáno**: soubor projekt neupravoval (nebo je beze změny z některé starší šablony, pak je v záloze), nahradila ho nová verze.
- **Ponecháno**: vlastní úprava, šablona se nezměnila.
- **Sloučeno**: změnila se úprava i šablona, každá jinde; `git merge-file` je spojil. Ověř, že soubor dává smysl.
- **Ke kontrole**: úprava i šablona změnily stejná místa, chybí `git`, soubor přidal projekt i nová šablona, nebo ho
  projekt smazal a šablona změnila. Soubor zůstal, jak byl; nová verze je v `pracovni/zaloha_<datum>/nova_sablona/`
  (u konfliktu sloučení, kdy je `git`, vedle i návrh se značkami `<<<<<<<` jako `.konflikt`). Převezmi změny šablony
  ručně a pak spusť `python3 -I SKILL_DIR/tools/novy_projekt.py <složka projektu> --vyreseno web/src/…` (volbu lze
  opakovat). Jako základ uloží přesně ten návrh, který je v záloze (zapamatovaný v `.skill_sablona/cekajici.json`),
  takže pozdější změny šablony přijdou při další aktualizaci; soubor v projektu nezmění. Bez záznamu uloží aktuální
  verzi šablony a řekne to. Do té doby se soubor hlásí při každé aktualizaci. Do ke kontrole patří i složka na místě
  souboru (nebo naopak) a na Windows a macOS cesty, které se liší jen velikostí písmen; ty skript nezmění.
- **Smazáno v projektu**: soubor projekt smazal a šablona ho nezměnila, zůstane smazaný.
- **Šablona už nemá**: soubor zůstal (skript nic nemaže) a hlásí se při každé aktualizaci. Zkontroluj, jestli ho web
  ještě potřebuje; případně ho smaž ručně a spusť `--vyreseno` s jeho cestou.
- **Přepsáno, původní verze v záloze**: projekt ze starší verze bez `.skill_sablona/`. Upravené soubory nahradila nová
  verze a původní jsou v `pracovni/zaloha_<datum>/puvodni/`; vlastní úpravy z nich převezmi (porovnej soubory).

Odkaz (symlink, junction) ve `web/`, `tools/`, `.skill_sablona/` nebo `pracovni/`, který vede mimo projekt, a odkaz
nebo složku na místě zálohy skript odmítne s hláškou POZOR a soubory za nimi přeskočí (bez zálohy nic nepřepíše).

`web/package-lock.json` (mění ho `npm install`) se neslučuje: změnila-li ho šablona, vezme se nový a starý jde do zálohy.

**Po aktualizaci projdi výpis s uživatelem** (skript řeší jen mechanické případy):
1. **Ke kontrole:** porovnej, co změnila šablona (`.skill_sablona/<soubor>` proti `nova_sablona/<soubor>` v záloze)
   a co projekt (`.skill_sablona/<soubor>` proti souboru v projektu). Uživateli řekni jednou dvěma větami, co je nového
   a co je jeho úprava, navrhni sloučení a po souhlasu ho udělej a spusť `--vyreseno`.
2. **Přepsáno, původní verze v záloze:** porovnej `puvodni/<soubor>` s novou verzí. Jsou-li v ní vlastní úpravy
   (ne jen starší stav šablony), nabídni jejich převzetí do nové verze.
3. **Sloučeno:** prohlédni výsledek (`git diff`), jestli dává smysl.
4. Ve `web/` `npm install`, `npm run data` a `npm run build`, pak `python3 -I tools/kontrola.py`.
Starou šablonu přihlášení `export_web.py` odmítne s výzvou k aktualizaci.

## Jména a Časová osa
`/jmena/`: která křestní jména se v rodě dědí – počet osob, století, řady po otci a po matce, rozpad po rodech, rozkliknutím konkrétní lidé (PR #237, arcao).
`/casova-osa/`: pruh života každého předka od narození do smrti; chybějící roky se odhadnou (z dětí, sňatku, rodičů) a pruh
bledne (PR #241, arcao). Žijící osoby obě stránky vynechávají (`web/src/lib/zivoty.js`, stejně jako Kalendář).

## Stránka osoby a vějíř od osoby
Stránka má dvě části. Nahoře **Příběh**: vyprávění z `data/vypraveni.md` a zajímavosti, kde je osoba jako první odkaz
(`pribehy.md` → Vyprávění u osob). Pod ním rodina, život, předci, místa a sbalené **Údaje ze zápisů**: všechna `f` seskupená pod nadpisy Narození a křest, Svatba, Rodiče,
děti a příbuzní, Práce, bydliště a majetek, Smrt a pohřeb, Jak je psáno jméno, Další podrobnosti (`web/src/lib/skupiny-faktu.js`, test
`tests/osoba`); nic se nevynechává, jen řadí podle začátku faktu.
**Odkazy ve vyprávění** si web doplní při sestavení sám (`web/src/lib/odkazy-pribehu.js`), jen podstatné: jména rodičů, manžela
či manželky a dětí v linii vedou na jejich stránky; malé číslo posune stránku na fakt o narození, svatbě a smrti a nejvýš na jednu
další datovanou událost (koupě, stěhování), šipka u faktu zpět. Shoda se hledá podle jmen, let a slov; kde není jasná, odkaz chybí. Chceš-li ho jinde, napiš ve `vypraveni.md` `[Jméno](/osoba/<adresa>/)`.
Stránka osoby ukazuje navíc (vzniká samo z dat, u žijících nic z toho kromě zmínek):
- **Doba, ve které žil** (pravý sloupec): doba z `web/src/lib/doby.json`, ve které prožil nejvíc dospělých let, portrét
  (`dokumenty.json` → `portret`), jinak kresba podle roku, pohlaví a doloženého povolání (`postava.js`), a `jak_se_zilo`. Texty jsou
  obecné; místní zvyky doplň v `doby.json` jen s pramenem. Události obce, které máš doložené, dej do `web.json` →
  `"udalosti": [{"rok": 1680, "text": "Ve vsi vypukl mor", "obce": ["Název z mista.json"]}]`; ukážou se lidem z té obce s věkem. Kresba není podoba člověka, popisek pod ní nech.
- **Povolání** – slova z faktů osoby (`slovaPovolani` v `web/src/lib/povolani.js`), po rozkliknutí i fakt, ze kterého jsou. Fakt začínající rokem se bere, jen když
  povolání stojí hned za rokem nebo datem („1880 zahradník …“, každá část za středníkem zvlášť); vojnu začni „na vojně …“. Kmotři, svědci a příbuzní se vynechávají.
- **Dům** – jen dům z `data/domy.json`, kde žilo víc předků.
- **Zajímavosti** – ty, kde je osoba jako první odkaz, celé; ostatní zmínky jen odkazem.
- **Život** – osa ze zápisů a faktů `* × †` (`web/src/lib/osa.js`, test `tests/osoba`). Věk je jen u událostí osoby samé. Že
  jde o křest dítěte, se pozná z faktu `děti: Jan 1820, Marie 1822`. Vychází-li popisek špatně, oprav datum nebo název zápisu.
- Tlačítko **vějíř předků** (`/vejir/?od=<osoba>`) – kreslí se v prohlížeči z `generated/fan_data.json` (dělá ho `npm run data`),
  obsahuje jen údaje, které jsou i v celém vějíři.

## Stránka Statistiky (volitelná)
`/statistiky/`: svatba a rodina, práce a domov, život a jména. Nadpis každé části je zjištění složené z dat, výpočet je sbalený
pod grafem. Kolik předků v které generaci známe, je na `/co-najit/#zname`. Počítá se jen z doložených údajů, žijící osoby se nevyužívají
(stejné pravidlo jako u stránky Jména, `web/src/lib/zivoty.js`). Stránka **vznikne a v menu je jen tehdy**, když je
v rodokmenu aspoň **15 zemřelých osob s doloženým rokem narození** (`MIN_OSOB` v `web/src/lib/stats.js`); jinak se
nevygeneruje vůbec. Jednotlivé části (svatby, rodiče, děti, délka života, jména, obce) se ukážou, jen když mají aspoň
**5 údajů** (`MIN_ROW`). Výběr větve a století má každý vlastní předem spočítanou stránku (`/statistiky/vetev-4-5/18-stoleti/`,
`web/src/lib/vyber-statistik.js`); vzniknou samy. Počet dětí se čte z faktu ve tvaru
`děti: Jan 1820, Marie 1822` (rodina se počítá jednou, i když fakt mají oba rodiče); bez něj se část „Děti v rodině“
nezobrazí. (Nástroj deti.py z PR #243 zatím převzatý není.)

**Povolání („Čím se živili“).** Skupiny a klíčová slova jsou v `web/src/lib/povolani.js` (24 širokých skupin inspirovaných
hlavními skupinami klasifikace HISCO: zemědělci, drobní držitelé, nádeníci a čeleď, řemesla po oborech, hostinští a obchod,
úředníci, učitelé a duchovní, vojáci, horníci a dělníci, lesníci, pastýři, doprava, lékaři a porodní báby, měšťané, chudí).
Slova jsou **česky, německy i latinsky**, protože matriky píšou všemi třemi (např. kovář / Schmied / faber ferrarius,
mlynář / Müller / molitor, chalupník / Häusler, nádeník / Tagelöhner / inquilinus). Sestavená jsou z veřejných slovníků
(WikiTree Help:Glossary Czech, FEEFHS Czech word list), z terminologie matrik a z hlavních skupin HISCO
(iisg.amsterdam, History of Work); v souboru jsou zdroje v komentáři. Slovo se hledá od začátku slova (pády se chytí),
`*schmied` i uvnitř složenin (Hufschmied), `magd$` jen jako celé slovo, `/regex/` je vlastní výraz.
Co se počítá: stejné fakty jako u Povolání na stránce osoby (společná funkce `faktyPovolani`); kdo měl víc živností, je
ve všech svých skupinách. **Povolání, které žádná skupina nezná, se neztratí:** fakt `povolání: Kolovrátkář` dá vlastní
řádek „Kolovrátkář“ (víc povolání v jednom faktu se dělí čárkou nebo středníkem).

Skupiny si projekt smí upravit v `data/web.json`, položka `povolani` (`export_web.py` ji předá do `site.json`, jinak platí
výchozí skupiny):
```json
"povolani": {
 "skupiny": [
  {"nazev": "Kolovrátkáři", "slova": ["kolovrátkář", "Drehorgelspieler"]},
  {"nazev": "Mlynáři", "slova": ["moučník"]},
  {"nazev": "Vojáci a četníci", "slova": ["legionář"], "nahradit": true}
 ],
 "odstranit": ["Žebráci a chudí"]
}
```
Nový `nazev` = nová skupina; název výchozí skupiny (bez ohledu na velikost písmen) slova **doplní**, s `"nahradit": true`
je **nahradí**; `odstranit` skupinu vypustí. Test: `node tests/povolani/test_povolani.mjs`.
