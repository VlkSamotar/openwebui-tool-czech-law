# 1. Zdroj dat – scrapování portálu Zákony pro lidi

* **Datum:** 2026-12-29
* **Stav:** Accepted

## Kontext a problém

Nástroj musí uživateli vracet aktuální znění českých právních předpisů a konkrétních paragrafů. Bylo třeba zvolit zdroj dat, který poskytne strukturovaný přístup k paragrafům, bude rychle integrovatelný a nebude vyžadovat rozsáhlou infrastrukturu.

## Zvažované varianty

1. **Varianta A: Oficiální API (e-Sbírka / Codexis)**
   - *Výhody:* stabilní strojové rozhraní, garance aktuálnosti.
   - *Nevýhody:* nutnost registrace/klíče, složitější integrace, možná omezení rozsahu.
2. **Varianta B: Vlastní databáze předpisů**
   - *Výhody:* rychlost a nezávislost na externím webu, možnost offline provozu.
   - *Nevýhody:* náročná údržba dat, velikost, nutnost pravidelné aktualizace.
3. **Varianta C: Scrapování portálu ZakonyProLidi.cz**
   - *Výhody:* rychlá implementace, strukturované paragrafy (kotvy `p<číslo>`), bez registrace.
   - *Nevýhody:* závislost na HTML struktuře webu, riziko změny layoutu, nutnost simulovat hlavičky prohlížeče.

## Rozhodnutí

Byla zvolena **Varianta C** – scrapování portálu [ZakonyProLidi.cz](https://www.zakonyprolidi.cz/) pomocí [`httpx`](../../main.py:13) a [`BeautifulSoup`](../../main.py:12).

Hlavní důvody: minimální doba do prvního funkčního výstupu, čitelně strukturované paragrafy bez nutnosti registrace a jednoduchá údržba v jednom souboru.

## Důsledky

### Pozitivní:

- Rychlý vývoj a jednoduchá architektura bez externí databáze.
- Přímý přístup k doslovnému znění paragrafů včetně odstavců.

### Negativní a kompromisy:

- Křehké CSS selektory a závislost na HTML struktuře třetí strany.
- V kódu je použito `verify=False` (vypnutí ověření TLS certifikátu) – bezpečnostní kompromis, který je třeba v budoucnu odstranit.
- Riziko omezení ze strany provozovatele webu (rate limiting, změna struktury).
