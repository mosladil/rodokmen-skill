# Rodokmen – fork mosladil

Upravená verze skillu [sarsonj/rodokmen-skill](https://github.com/sarsonj/rodokmen-skill) (autor Jindřich Šaršon), se kterým
Claude hledá předky v matrikách a staví rodinný web. Tady je popsané **jen to, co je v tomto forku navíc**. Co skill umí,
co k němu potřebujete a jak zachází s archivy a soukromím, je v
[README originálu](https://github.com/sarsonj/rodokmen-skill#readme).

**Aktuální verze: 0.13.1+mos.29 (vydána 1. 1. 2027; fork nad 0.13.1, viz [FORK.md](FORK.md)).** Změny po verzích jsou
v [CHANGELOG.md](CHANGELOG.md).

[Co je navíc](#co-je-navíc) · [Co říct Claudovi](#co-říct-claudovi) · [Pravidla navíc](#pravidla-navíc) · [Instalace](#instalace) · [Aktualizace](#aktualizace) · [Odkud co je](#odkud-co-je)

![Úvodní stránka rodinného webu s předky po otci, příběhy a vějířem](docs/fork/uvod.jpg)

*Úvod ukázkového webu, rodina Novákových je vymyšlená. Sami si ho spustíte větou „Ukaž mi ukázkový web.“ Jak vypadá
[stránka předka](docs/funkce/pribehy.md#stránka-předka), uvidíte v přehledu funkcí.*

## Co je navíc
Každý název vede na popis s obrázkem, s tím, kde funkci najdete a co k ní musí být v datech.

### Vyprávět rodinnou historii
| Funkce | K čemu je |
|---|---|
| [Stránka předka](docs/funkce/pribehy.md#stránka-předka) | vyprávění, rodina se sourozenci, celý život na ose a doba, ve které žil |
| [Kdo to je](docs/funkce/pribehy.md#kdo-to-je) | po najetí na jméno v textu se ukáže, o koho jde a jak je s vámi příbuzný |
| [Čtení příběhů za sebou](docs/funkce/pribehy.md#čtení-příběhů-za-sebou) | příběhy jdou po stoletích, z jednoho přejdete rovnou na další |
| [Příběhy rodů](docs/funkce/pribehy.md#příběhy-rodů) | rody čtyř prarodičů na kartách, každý se svým příběhem od nejstaršího předka po dnešek |
| [Kresby a obrázky v příbězích](docs/funkce/pribehy.md#kresby-a-obrázky-v-příbězích) | každý příběh má vlastní kresbu, všechny v jednom stylu, a dobové obrázky |
| [Rodinné vzorce a výběr zajímavostí](docs/funkce/pribehy.md#rodinné-vzorce-a-výběr-zajímavostí) | co se v rodině opakuje, od svateb kvůli dítěti po rodiny, které se znaly už od křtu |
| [Výběr podle rodu](docs/funkce/pribehy.md#výběr-podle-rodu) | jen příběhy, zajímavosti a čísla babiččiny nebo dědečkovy větve |
| [Jména v rodině](docs/funkce/pribehy.md#jména-v-rodině) | která křestní jména se dědila, kdy se nosila a kolik generací po sobě |
| [Statistiky podle rodu a století](docs/funkce/pribehy.md#statistiky-podle-rodu-a-století) | čísla pro celou rodinu, jednu větev nebo jedno století |
| [Čí je to předek](docs/funkce/pribehy.md#čí-je-to-předek) | u každého předka strana rodiny, blízký vztah a cesta až k vám |
| [Odkud víme zajímavosti](docs/funkce/pribehy.md#odkud-víme-zajímavosti) | pod zajímavostí je výřez přesného místa v zápisu |
| [Zdroje pod příběhem](docs/funkce/pribehy.md#zdroje-pod-příběhem) | z příběhu se dostanete k zápisům, ze kterých vznikl |
| [Úvodní stránka z dat](docs/funkce/pribehy.md#úvodní-stránka-z-dat) | jména předků po otci, příběhy, vějíř a novinky se na úvodu obnoví samy |
| [Procházka životem](docs/funkce/pribehy.md#procházka-životem) | život krok za krokem s věkem, zápisy a mapou |
| [Cesta časem](docs/funkce/pribehy.md#cesta-časem) | od dneška rodič za rodičem k nejstaršímu předkovi |
| [Kronika rodu](docs/funkce/pribehy.md#kronika-rodu) | události všech rodů na jedné ose |
| [Proměna rodu](docs/funkce/pribehy.md#proměna-rodu) | předkové jedné linie v oblečení své doby |
| [Co je nového](docs/funkce/pribehy.md#co-je-nového) | krátké zprávy o posledních nálezech |
| [Přehledné menu](docs/funkce/pribehy.md#přehledné-menu) | nejčtenější stránky jedním klepnutím, ostatní ve třech skupinách |
| [Rychlé hledání](docs/funkce/pribehy.md#rychlé-hledání) | lidé, obce, příběhy a zápisy hned při psaní, výsledek otevře stránku na místě výskytu |

### Vydat se na místa
| Funkce | K čemu je |
|---|---|
| [Místa života](docs/funkce/mista.md#místa-života) | mapka, kde se předek narodil, bydlel, zemřel a kde je pohřben |
| [Výlet po stopách](docs/funkce/mista.md#výlet-po-stopách) | trasa přes tato místa v Google Maps nebo na Mapy.com |
| [Cesta na místo](docs/funkce/mista.md#cesta-na-místo) | každou obec otevřete v mapě a naplánujete k ní cestu |
| [Stará mapa obce](docs/funkce/mista.md#stará-mapa-obce) | vojenská mapa z let 1836–1852 s vyznačenými domy předků |

### Přečíst staré zápisy
| Funkce | K čemu je |
|---|---|
| [Vysvětlivky v přepisu](docs/funkce/pismo.md#vysvětlivky-v-přepisu) | klepnete na staré slovo a vidíte, co znamená |
| [Cvičení a slovníček](docs/funkce/pismo.md#cvičení-a-slovníček) | naučíte se číst na zápisech vlastní rodiny |
| [Vybledlé zápisy](docs/funkce/pismo.md#vybledlé-zápisy) | zesílené písmo pod originálem |

### Hledat v pramenech
| Funkce | K čemu je |
|---|---|
| [Padlí a pomníky](docs/funkce/prameny.md#padlí-a-pomníky) | jména na pomnících v obci a evidence padlých vojáků |
| [Hroby](docs/funkce/prameny.md#hroby) | zemřelí z hřbitovních pasportů obcí |
| [Archivní fondy](docs/funkce/prameny.md#archivní-fondy) | který archiv má knihy a spisy k obci nebo panství |
| [Staré listiny](docs/funkce/prameny.md#staré-listiny) | nejstarší listiny o obcích, hlavně klášterních |
| [Co ještě najít](docs/funkce/prameny.md#co-ještě-najít) | chybějící zápisy od nejsnazších, a které nejisté vazby potvrdit nejdřív |
| [Co je v knize přečtené](docs/funkce/prameny.md#co-je-v-knize-přečtené) | nečte se dvakrát totéž a je vidět, co zbývá |
| [Co už víme](docs/funkce/prameny.md#co-už-víme) | vše o osobě, obci nebo zápisu během chvilky |
| [Příbuzní rodiče](docs/funkce/prameny.md#příbuzní-rodiče) | u kterých předků byli rodiče pokrevně příbuzní, i když to v zápisu není |
| [Prověrka stromu](docs/funkce/prameny.md#prověrka-stromu) | od výchozí osoby zpět ověří, že každý předek do rodokmenu opravdu patří |
| [Stopy k návratu](docs/funkce/prameny.md#stopy-k-návratu) | co teď nejde prověřit se neztratí a má svůj čas |
| [Knihy bez rejstříku](docs/funkce/prameny.md#knihy-bez-rejstříku) | správný rok se najde na pár stažení |
| [Návštěva archivu](docs/funkce/prameny.md#návštěva-archivu) | co si objednat a na místě rada ke každé fotce z mobilu |
| [Žádosti archivům a úřadům](docs/funkce/prameny.md#žádosti-archivům-a-úřadům) | přehled, na co se čeká |
| [Místo na disku](docs/funkce/prameny.md#místo-na-disku) | ze starých konverzací zůstane text, zmizí jen obrázky |

### Sdílet web s rodinou
| Funkce | K čemu je |
|---|---|
| [Vlastní web na Cloudflare](docs/funkce/sdileni.md#vlastní-web-na-cloudflare) | web zdarma na Cloudflare, za rodinnou otázkou a na vaší doméně |
| [Přepínač rodokmenů](docs/funkce/sdileni.md#přepínač-rodokmenů) | víc rodokmenů v rodině propojených pod názvem webu |
| [Žijící na webu](docs/funkce/sdileni.md#žijící-na-webu) | sami určíte, jestli o nich web ukáže víc než jméno a rok narození |

## Co říct Claudovi
Stačí napsat větu, přesné znění není potřeba.

| Řekněte | Co Claude udělá |
|---|---|
| **Ověřit** | |
| „Prověř strom od začátku.“ | u každé vazby dítě–rodič zjistí, čím je doložená a co jí odporuje, slabé ověří v matrikách |
| „Zkontroluj nezávisle poslední zápisy.“ | jiný pomocník je přečte naslepo a porovná s daty, předem řekne spotřebu |
| „Měl některý náš předek příbuzné rodiče?“ | najde společné předky i zmínky v oddacích zápisech |
| **Hledat dál** | |
| „Co se dá najít nejsnáz?“ | seřadí chybějící zápisy a nejisté vazby podle toho, co přinesou |
| „Co víme o Janu Novákovi?“ | vypíše vše z dat i deníku, než začne hledat znovu |
| „Co čeká na mě?“ | připomene odložené stopy a rozhodnutí |
| „Připrav žádost matričnímu úřadu.“ | napíše koncept a hlídá odpověď, odesíláte ji vy |
| „Připrav mi návštěvu archivu v Zámrsku.“ | sepíše, co objednat, a na místě radí ke každé fotce |
| **Vyprávět** | |
| „Co se v naší rodině opakuje?“ | najde rodinné vzorce a navrhne zajímavosti |
| „Napiš příběh babiččina rodu.“ | sepíše příběh z doložených zápisů a nakreslí k němu obrázek |
| „Napiš vyprávění k Janu Novákovi.“ | přidá na stránku předka pár čtivých vět |
| **Web a úklid** | |
| „Zveřejni web na Cloudflare.“ | nasadí web za rodinnou otázku |
| „Ukliď staré konverzace.“ | uvolní místo na disku, text konverzací zůstane |

## Pravidla navíc
Podle nich Claude v tomto forku pracuje sám, nemusíte je připomínat. Odkaz vede na celé znění.

- **Vazba, ne jen osoba.** I předek s vlastním zápisem může být cizí, proto se hodnotí každé spojení dítěte s rodičem
  ([kontroly](skills/rodokmen/reference/kontroly.md)).
- **Předky odpojuje jen s vaším souhlasem** a ukáže doklady pro i proti ([kontroly](skills/rodokmen/reference/kontroly.md)).
- **Kontrola je hotová, až když je vyřízený každý nález,** ne když je vypsaný v konverzaci ([kontroly](skills/rodokmen/reference/kontroly.md)).
- **Shoda jména nestačí.** Dvě osoby spojí jen dva nezávislé znaky, třeba dům a oba rodiče ([metodika](skills/rodokmen/reference/metodika.md)).
- **„Nenalezeno“ jen s rozsahem,** tedy které roky a snímky jsou přečtené ([metodika](skills/rodokmen/reference/metodika.md)).
- **Jména dětí prarodiče neprozradí.** Na dvou rodokmenech to nevycházelo lépe než náhoda ([souvislosti](skills/rodokmen/reference/souvislosti.md)).
- **Nejdřív vlastní data, pak archiv.** Co už je v deníku přečtené, se znovu nestahuje ([návod](skills/rodokmen/SKILL.md)).
- **Žádosti nikdy neposílá sám,** jen je připraví ([žádosti](skills/rodokmen/reference/zadosti.md)).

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

## Odkud co je
Strom a Rozrod, stránky obcí, Domy předků, tištěnou knihu, podcast, animace a další nástroje napsali autoři jiných forků.
Z jejich práce vycházejí i některé pokyny a pravidla výše. Kdo co udělal a co je proti jejich verzi změněné, je ve [FORK.md](FORK.md).

Licence [MIT](LICENSE), autor skillu je Jindřich Šaršon. Autoři převzatých částí jsou ve [FORK.md](FORK.md) a [NOTICE](NOTICE).
