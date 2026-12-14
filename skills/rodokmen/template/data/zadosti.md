# Žádosti archivům, matričním úřadům a obcím

Přehled žádostí, které jsme poslali nebo chystáme, a co na ně přišlo. Na web jen se souhlasem (`web.json` → `"zadosti_na_webu": true`).
Co by šlo zjistit, ale zatím o to nežádáme, patří do `archivni_dotazy.md`.

Stav: koncept → odesláno → odpověď s dalším krokem (čeká na úhradu, doplnit doklady, odpověď – zpracovat)
→ vyřízeno / zamítnuto / opuštěno. Otevřená zůstává, dokud je co udělat.
- Koncept je v `pracovni/zadosti/`, odkaz k odeslání z něj udělá `python3 -I tools/mailto.py <koncept.md>`.
- Odesláno: datum, kdy uživatel žádost poslal. Bez odpovědi déle než 30 dní → připomenout.
- Odpověď, po které je ještě co udělat, zůstává v Otevřených a do Stavu přijde další krok. Vyřízeno, zamítnuto
  nebo opuštěno: výsledek do dat a do `research_log.md`, řádek přesunout do Uzavřených.
- Na jeden archiv nanejvýš jedna otevřená žádost.
- Vaše adresa, telefon a e-mail sem nepatří, jen do konceptů v `pracovni/` (nejdou do gitu ani na web).
- Kanál: datová schránka (ID schránky), e-mail, pošta. Čeká na: čísla žádostí, na jejichž odpověď tahle čeká (údaje
  z odpovědi se do ní doplní) – posílá se až potom. Pro koho: jména nebo čísla osob z `osoby.py` (na webu odkazy).
- Kontrola a přehled: `python3 -I tools/zadosti.py kontrola` / `prehled`. Na web (stránka Žádosti s plánem
  a závislostmi) jen když je ve `web.json` `"zadosti_na_webu": true`; koncepty a kontakty na web nejdou nikdy.

## Otevřené
| # | Komu | Co | Pro koho | Kanál | Odesláno | Stav | Čeká na | Koncept / podklady |
|---|---|---|---|---|---|---|---|---|

## Odloženo
| # | Komu | Co | Pro koho | Kanál | Odesláno | Stav | Čeká na | Koncept / podklady |
|---|---|---|---|---|---|---|---|---|

## Uzavřené
| # | Komu | Co | Pro koho | Kanál | Odesláno | Stav | Čeká na | Koncept / podklady |
|---|---|---|---|---|---|---|---|---|

## Podrobnosti
<!-- Volitelné, jeden blok na žádost:
### 1 Křest dědečka (1924)
- **Proč:** co odpověď rozhodne
- **Žádáme:** kopii celého zápisu o narození …   (řádek může být víckrát)
- **Souvisí:** 3, 5
- **Lhůta:** úřad obvykle do 30 dnů
- **Poplatek:** správní poplatek (sdělí úřad)
- **Přílohy:** můj rodný list
- **Poznámka:** …   (víckrát)
- **Nahrazeno:** 7   (u žádosti sloučené do jiné)
-->
