# Vydat se na místa
[← Všechny funkce](../../README.md#co-je-navíc)

Obrázek je z ukázkového webu s vymyšlenou rodinou Novákových.

## Místa života
Mapka, kde se člověk narodil, oženil nebo vdal, bydlel, zemřel a kde je pohřben. Po klepnutí na značku se ukáže údaj, ze kterého
místo pochází, pod mapkou jsou odkazy na stránky obcí. Obce svědků, kmotrů a příbuzných se vynechávají.

![Mapka míst života a výlet po stopách Josefa Pokorného](../fork/mapka.jpg)

- **Na webu:** stránka osoby, oddíl Místa.
- **Potřebuje:** aspoň dvě různá místa a jejich polohu v `data/mista.json`. Kdo může ještě žít, mapku nemá, pokud žijící na webu
  výslovně nepovolíte.

## Výlet po stopách
Trasa od místa narození až po hrob. Jedním klepnutím se otevře v Google Maps nebo na Mapy.com, kratší i na kole nebo pěšky. Jde podle
života, takže to nemusí být nejkratší cesta. Místa přes 500 km od ostatních, třeba za oceánem, se vynechají.

- **Na webu:** stránka osoby, pod mapkou míst života.
- **Potřebuje:** totéž co mapka.

## Cesta na místo
Odkazy, které obec otevřou v Google Maps nebo na Mapy.com a naplánují k ní cestu. U domu vedou do středu obce, protože jeho přesnou
polohu neznáme. Mapovým službám se nic neposílá, dokud na odkaz neklepnete, a pak jen poloha.

- **Na webu:** stránka obce, stránka domu a okénka map.
- **Potřebuje:** polohu obce v `data/mista.json`.

## Stará mapa obce
Obec na vojenské mapě z let 1836–1852 a na ní červeně vyznačené domy, ve kterých předkové bydleli.

- **Na webu:** stránka obce, pod domy předků.
- **Řekněte Claudovi:** „Přidej k obcím starou vojenskou mapu.“
- **Potřebuje:** dům s výřezem ze staré mapy, u kterého je známá přesná poloha. Mapu stáhne Claude ze služby CENIA.
