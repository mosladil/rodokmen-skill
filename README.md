# Rodokmen – fork mosladil

Upravená verze skillu [sarsonj/rodokmen-skill](https://github.com/sarsonj/rodokmen-skill) (autor Jindřich Šaršon), se kterým
Claude hledá předky v matrikách a staví rodinný web. Tady je popsané **jen to, co je v tomto forku navíc**. Co skill umí,
co k němu potřebujete a jak zachází s archivy a soukromím, je v
[README originálu](https://github.com/sarsonj/rodokmen-skill#readme).

**Aktuální verze: 0.13.1+mos.13 (vydána 28. 12. 2026; fork nad 0.13.1, viz [FORK.md](FORK.md)).** Změny po verzích jsou
v [CHANGELOG.md](CHANGELOG.md).

## Web
Všechny obrázky jsou z ukázkového webu s vymyšlenou rodinou Novákových. Sami si ho spustíte větou *„Ukaž mi ukázkový web.“*

**Přehledné menu.** Dvacet stránek je ve čtyřech skupinách (Příběhy, Předci, Místa a doby, Prameny) a u každé je napsané,
k čemu slouží. Na mobilu se tytéž skupiny rozbalují pod sebou.

![Menu s rozbalenou skupinou Předci](docs/fork/menu.jpg)

**Procházka životem.** Život předka krok za krokem: rok, událost, věk, výřez zápisu, co se mezitím dělo ve světě, a mapa, která
ukazuje cestu z místa na místo. Ovládá se tlačítky, šipkami i přejetím prstem.

![Procházka životem Jana Nováka, svatba 1919](docs/fork/zivot.jpg)

**Příběh a doba vedle sebe.** Na stránce osoby je vlevo vyprávění a fakta, vpravo doba, ve které člověk žil, s fotografií nebo
kresbou v dobovém oblečení a s tím, co se za jeho života dělo.

![Stránka osoby s příběhem a panelem doby](docs/fork/osoba.jpg)

**Místa života.** Na stránce osoby je mapka, kde se člověk narodil, oženil nebo vdal, bydlel, zemřel a kde je pohřben. Po klepnutí na
značku se ukáže údaj, ze kterého místo pochází. Mapku má jen ten, u koho známe aspoň dvě různá místa.

**Výlet po stopách.** Pod mapkou míst života je trasa od místa narození až po hrob. Jedním klepnutím se otevře v Google Maps nebo na
Mapy.com, kratší i na kole nebo pěšky. Místa dál než jednodenní cesta, třeba za oceánem, se do trasy nepočítají.

![Mapka míst života a výlet po stopách Josefa Pokorného](docs/fork/mapka.jpg)

**Cesta na místo.** U obcí, domů a v okénkách map jsou odkazy, které místo otevřou v Google Maps nebo na Mapy.com a naplánují k němu
cestu. U domu vedou do středu obce, protože jeho přesnou polohu neznáme.

**Kronika rodu.** Události všech rodů na jedné ose od nejstaršího předka po dnešek, i s dobami, které rodina prožila. Vlevo je rok
a uzel se znakem narození, sňatku nebo úmrtí; při posouvání zůstává nahoře vidět, kde v čase právě jste. Vybírat jde podle rodu,
století a druhu události. Stejnou osu má i stránka osoby, domu a doby.

![Kronika rodu Novákových, 1757–1857](docs/fork/kronika.jpg)

**Proměna rodu.** Předkové jedné linie vedle sebe, každý v oblečení své doby a s předmětem podle povolání.

![Proměna rodu od roku 1694 do 20. století](docs/fork/promena.jpg)

**Čtení starého písma.** V přepisu zápisu klepnete na podtržené slovo a hned vidíte, co znamená. Zvláštní stránka nabízí cvičení
na vašich vlastních zápisech, tabulku starého pravopisu a slovníček latinských, německých a staročeských slov.

![Přepis zápisu s vysvětlením slova dczera](docs/fork/prepis.jpg)

![Cvičení ve čtení a tabulka starého pravopisu](docs/fork/pismo.jpg)

**Co je nového.** Krátké zprávy o posledních nálezech s výřezem zápisu, na úvodní stránce i zvlášť. Kdo se na web vrátí,
pozná nové zprávy podle štítku.

![Stránka Co je nového](docs/fork/novinky.jpg)

**Na mobilu** funguje totéž:

<img src="docs/fork/mobil.jpg" alt="Menu a procházka životem na mobilu" width="620">

## Hledání a práce s prameny
- **Padlí a hroby:** `valecne_hroby.py` najde pomníky v obci se jmény padlých a evidenci vojáků rakousko-uherské armády,
  `hroby.py` zemřelé z hřbitovních pasportů obcí.
- **Archivní fondy:** `narp.py` řekne, který archiv má fondy k obci nebo panství.
- **Knihy bez rejstříku:** Claude hledá správný rok půlením, ne snímek po snímku. Ve 200 snímcích mu stačí nejvýš asi 8 stažení.
- **Staré listiny:** návod, jak na Monasterium.net najít listiny o obcích, které patřily klášterům.
- **Vybledlé zápisy:** `zesil_snimek.py` písmo zesílí a ukáže pod originálem.
- **Žádosti archivům a úřadům:** přehled, na co se čeká, kontrola a volitelná stránka s plánem.

## Převzato z jiných forků
Strom a Rozrod, stránky obcí, Domy předků, tištěnou knihu, podcast, animace a další nástroje napsali autoři jiných forků.
Kdo co udělal a co je proti jejich verzi změněné, je ve [FORK.md](FORK.md).

## Instalace
V terminálu (potřebujete git):
```
claude plugin install rodokmen --marketplace mosladil/rodokmen-skill
```
Pak aplikaci restartujte. Potřebné programy a postup pro Codex popisuje
[originál](https://github.com/sarsonj/rodokmen-skill#instalace), jen v příkazech nahraďte `sarsonj` za `mosladil`.

## Aktualizace
Napište **„Aktualizuj plugin rodokmen“** a aplikaci restartujte. Rozpracovaný projekt vám Claude při další práci sám nabídne
aktualizovat, vaše data a vlastní úpravy zůstanou.

## Licence
[MIT](LICENSE), autor skillu je Jindřich Šaršon. Autoři převzatých částí jsou ve [FORK.md](FORK.md) a [NOTICE](NOTICE).
