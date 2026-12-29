# Správa repozitáře rodokmen-skill

Vydání nové verze: zvedni číslo ve třech místech najednou – `.claude-plugin/plugin.json` (`version`),
`skills/rodokmen/VERZE` (podle něj Claude u uživatele pozná, že má aktualizovat projekt) a README nahoře
„Aktuální verze: X.Y.Z (vydána D. M. RRRR)“. README popisuje jen změny tohoto forku, text originálu do něj nepatří.
README je rozcestník. Nová funkce = jeden řádek v jeho přehledu a jeden oddíl v souboru skupiny v `docs/funkce/` (k čemu je,
obrázek z ukázkového webu do `docs/fork/`, Na webu, Řekněte Claudovi, Potřebuje). Hlídá to `tests/readme/test_readme.py`.
Do `CHANGELOG.md` přidej nahoru sekci `## X.Y.Z – D. M. RRRR` (Nové / Opravy / Návody, krátké odrážky pro uživatele,
čísla issues jako `#11`). Po commitu a pushi vytvoř tag a vydání na GitHubu s textem té sekce:
`awk '/^## X.Y.Z /{f=1;next} /^## /{f=0} f' CHANGELOG.md > /tmp/notes.md && gh release create vX.Y.Z --target main --title "X.Y.Z" --notes-file /tmp/notes.md`.
Mění-li se formát mezi `tools/` a `template/web/`, otestuj i aktualizaci projektu založeného předchozí verzí
(`novy_projekt.py` na stejnou složku, `npm install`, `npm run data`, `npm run build`).

Návody (`skills/rodokmen/SKILL.md`, `reference/*.md`) nesmí kynout. Každé pravidlo je celé jen na jednom místě, jinde na něj
vede nejvýš věta s odkazem. Než přidáš nové (i z cizího PR), prohledej návody, jestli už tam není, a radši uprav
stávající. `SKILL.md` se čte při každém použití: patří do něj jen to, co platí vždy, podrobnosti do `reference/`.
Příklad jen tam, kde bez něj pravidlo není jasné. U každého vydání porovnej velikost návodů s předchozí verzí.
