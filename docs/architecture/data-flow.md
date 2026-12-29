# Datové toky

## Vyhledání předpisů

Sekvenční diagram průchodu voláním [`vyhledat_predpisy_a_paragrafy()`](../../main.py:38):

```mermaid
sequenceDiagram
    autonumber
    actor Uzivatel
    participant LLM as LLM model
    participant Nastroj as Tools
    participant Portal as ZakonyProLidi.cz

    Uzivatel->>LLM: Který zákon upravuje výpovědní dobu?
    LLM->>Nastroj: vyhledat_predpisy_a_paragrafy("výpovědní doba")
    Nastroj->>Portal: GET /hledani?q=...
    Portal-->>Nastroj: HTML stránka s výsledky
    Nastroj->>Nastroj: Parsování přes BeautifulSoup
    alt Nalezeny výsledky
        Nastroj-->>LLM: Markdown seznam předpisů
    else Nic nenalezeno
        Nastroj-->>LLM: Zpráva o nenalezení
    end
    LLM-->>Uzivatel: Odpověď s odkazy na zákony
```

## Získání paragrafu

Sekvenční diagram průchodu voláním [`ziskat_paragraf()`](../../main.py:112):

```mermaid
sequenceDiagram
    autonumber
    actor Uzivatel
    participant LLM as LLM model
    participant Nastroj as Tools
    participant Portal as ZakonyProLidi.cz

    Uzivatel->>LLM: Jak zní § 51 zákona č. 89/2012 Sb.?
    LLM->>Nastroj: ziskat_paragraf(89, 2012, "51")
    Nastroj->>Portal: GET /cs/2012-89
    Portal-->>Nastroj: HTML stránka zákona
    Nastroj->>Nastroj: Vyhledá kotvu p51 a posbírá bloky
    Nastroj-->>LLM: Doslovné znění § 51
    LLM-->>Uzivatel: Citace paragrafu
```

## Popis zpracování

1. **Vstup** – LLM rozhodne, kterou funkci zavolá, a předá parametry.
2. **HTTP požadavek** – [`httpx.AsyncClient`](../../main.py:54) stáhne stránku s `timeout` z ventilu a sleduje redirecty.
3. **Parsování** – [`BeautifulSoup`](../../main.py:61) vyhledá kontejnery výsledků, resp. kotvu konkrétního paragrafu (`id="p<číslo>"`).
4. **Formátování** – výsledek se poskládá do Markdown řetězce vhodného k zobrazení v chatu.
5. **Chybové stavy** – při nenalezení nebo selhání HTTP se vrací srozumitelná chybová zpráva.
