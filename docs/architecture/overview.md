# Architektura systému

Nástroj **Zákony ČR** je plugin (Tool) pro **OpenWebUI**, který jazykovému modelu (LLM) zpřístupňuje dvě funkce pro práci s českými právními předpisy. Nástroj nedisponuje vlastní databází – data získává parsováním veřejného webu [Zákony pro lidi](https://www.zakonyprolidi.cz/).

## Kontextový diagram (C4 – úroveň 1)

```mermaid
flowchart LR
    Uzivatel[Uživatel]
    OpenWebUI[OpenWebUI]
    LLM[LLM model]
    Tool[Nástroj Zákony ČR]
    Portal[Portál Zákony pro lidi]

    Uzivatel -->|pokládá dotaz| OpenWebUI
    OpenWebUI -->|předává kontext| LLM
    LLM -->|volá funkce nástroje| Tool
    Tool -->|HTTP GET + parsování HTML| Portal
```

## Kontejnerový diagram (C4 – úroveň 2)

```mermaid
flowchart TD
    subgraph OpenWebUIVrstva[OpenWebUI]
        Chat[Chat / LLM]
    end

    subgraph Nastroj[openwebui-tool-czech-law]
        Trida[Tools]
        Konfigurace[Valves]
        Hledani[vyhledat_predpisy_a_paragrafy]
        Paragraf[ziskat_paragraf]
    end

    subgraph Externi[Externí služby]
        Portal[ZakonyProLidi.cz]
    end

    Chat -->|volá| Trida
    Trida --> Konfigurace
    Trida --> Hledani
    Trida --> Paragraf
    Hledani -->|GET /hledani| Portal
    Paragraf -->|GET /cs/rok-cislo| Portal
```

## Komponenty

| Komponenta | Popis |
| --- | --- |
| [`Tools`](../../main.py:17) | Hlavní třída nástroje s metodami pro vyhledávání a čtení paragrafů. |
| [`Tools.Valves`](../../main.py:19) | Pydantic model konfigurace (`timeout`). |
| [`vyhledat_predpisy_a_paragrafy()`](../../main.py:38) | Vyhledá předpisy podle dotazu. |
| [`ziskat_paragraf()`](../../main.py:112) | Vrátí doslovné znění konkrétního paragrafu. |

## Technologický stack

- **Python 3** – implementace nástroje.
- **httpx** – asynchronní HTTP klient s podporou redirectů a timeoutu.
- **beautifulsoup4** – parsování a procházení HTML.
- **pydantic** – definice konfiguračních ventilů (Valves).
