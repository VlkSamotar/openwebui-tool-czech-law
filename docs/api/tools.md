# API nástroje

Nástroj zpřístupňuje dvě asynchronní funkce. Obě vracejí řetězec `str` formátovaný jako Markdown určený k zobrazení v chatu.

## vyhledat_predpisy_a_paragrafy

Definice: [`vyhledat_predpisy_a_paragrafy()`](../../main.py:38)

Vyhledá předpisy a konkrétní paragrafy na portálu ZakonyProLidi.cz podle klíčových slov, tématu nebo běžného dotazu.

### Parametry

| Parametr | Typ | Popis |
| --- | --- | --- |
| `dotaz` | `str` | Hledaný výraz nebo téma (např. `výpovědní doba zaměstnance`, `zbraně a střelivo`). |

### Návratová hodnota

`str` – Markdown seznam nalezených zákonů s číslem, rokem, případným paragrafem a úryvkem.

## ziskat_paragraf

Definice: [`ziskat_paragraf()`](../../main.py:112)

Získá přesné a platné znění konkrétního paragrafu ze zadaného zákona ČR.

### Parametry

| Parametr | Typ | Popis |
| --- | --- | --- |
| `cislo_zakona` | `int` | Číslo předpisu (např. `89`). |
| `rok_zakona` | `int` | Rok vyhlášení (např. `2012`). |
| `paragraf` | `str` | Číslo paragrafu (např. `1`, `51`, `255a`). |

### Návratová hodnota

`str` – Doslovné platné znění paragrafu včetně všech odstavců a písmen.

## Konfigurace (Valves)

Konfigurace je definována modelem [`Tools.Valves`](../../main.py:19):

| Ventil | Typ | Výchozí hodnota | Popis |
| --- | --- | --- | --- |
| `timeout` | `int` | `15` | Timeout v sekundách pro načtení předpisu. |
