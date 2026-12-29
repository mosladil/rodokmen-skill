# Rodokmen – fork mosladil

Upravená verze skillu [sarsonj/rodokmen-skill](https://github.com/sarsonj/rodokmen-skill) (autor Jindřich Šaršon), se kterým
Claude hledá předky v matrikách a staví rodinný web. Tady je popsané **jen to, co je v tomto forku navíc**. Co skill umí,
co k němu potřebujete a jak zachází s archivy a soukromím, je v
[README originálu](https://github.com/sarsonj/rodokmen-skill#readme).

**Aktuální verze: 0.13.1+mos.14 (vydána 29. 12. 2026; fork nad 0.13.1, viz [FORK.md](FORK.md)).** Změny po verzích jsou
v [CHANGELOG.md](CHANGELOG.md).

[Co je navíc](#co-je-navíc) · [Instalace](#instalace) · [Aktualizace](#aktualizace) · [Odkud co je](#odkud-co-je)

![Stránka osoby s příběhem a panelem doby](docs/fork/osoba.jpg)

*Stránka předka na ukázkovém webu, rodina Novákových je vymyšlená. Sami si ho spustíte větou „Ukaž mi ukázkový web.“*

## Co je navíc
Každý název vede na popis s obrázkem, s tím, kde funkci najdete a co k ní musí být v datech.

### Vyprávět rodinnou historii
| Funkce | K čemu je |
|---|---|
| [Příběh a doba vedle sebe](docs/funkce/pribehy.md#příběh-a-doba-vedle-sebe) | na stránce předka je vyprávění a vedle něj doba, ve které žil |
| [Čtení příběhů za sebou](docs/funkce/pribehy.md#čtení-příběhů-za-sebou) | příběhy jdou podle doby, z jednoho přejdete rovnou na další |
| [Úvodní stránka z dat](docs/funkce/pribehy.md#úvodní-stránka-z-dat) | příběhy, novinky a čísla se na úvodu obnoví samy |
| [Procházka životem](docs/funkce/pribehy.md#procházka-životem) | život krok za krokem s věkem, zápisy a mapou |
| [Kronika rodu](docs/funkce/pribehy.md#kronika-rodu) | události všech rodů na jedné ose |
| [Proměna rodu](docs/funkce/pribehy.md#proměna-rodu) | předkové jedné linie v oblečení své doby |
| [Co je nového](docs/funkce/pribehy.md#co-je-nového) | krátké zprávy o posledních nálezech |
| [Přehledné menu](docs/funkce/pribehy.md#přehledné-menu) | stránky ve čtyřech skupinách, i na mobilu |

### Vydat se na místa
| Funkce | K čemu je |
|---|---|
| [Místa života](docs/funkce/mista.md#místa-života) | mapka, kde se předek narodil, bydlel, zemřel a kde je pohřben |
| [Výlet po stopách](docs/funkce/mista.md#výlet-po-stopách) | trasa přes tato místa v Google Maps nebo na Mapy.com |
| [Cesta na místo](docs/funkce/mista.md#cesta-na-místo) | každou obec otevřete v mapě a naplánujete k ní cestu |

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
| [Knihy bez rejstříku](docs/funkce/prameny.md#knihy-bez-rejstříku) | správný rok se najde na pár stažení |
| [Žádosti archivům a úřadům](docs/funkce/prameny.md#žádosti-archivům-a-úřadům) | přehled, na co se čeká |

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
Kdo co udělal a co je proti jejich verzi změněné, je ve [FORK.md](FORK.md).

Licence [MIT](LICENSE), autor skillu je Jindřich Šaršon. Autoři převzatých částí jsou ve [FORK.md](FORK.md) a [NOTICE](NOTICE).
