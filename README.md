# Zákony ČR – nástroj pro OpenWebUI (Zákony pro lidi)

> Nástroj pro OpenWebUI, který vyhledává české právní předpisy podle tématu a vrací doslovné znění konkrétních paragrafů z portálu [Zákony pro lidi](https://www.zakonyprolidi.cz/).

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0--or--later-blue.svg)](LICENSE)

## Upozornění / Právní doložka

> Tento nástroj slouží výhradně pro osobní, studijní a výzkumné účely jako demonstrační integrace OpenWebUI. Nástroj neprovádí plošné stahování databáze, ale pouze jednorázové vyhledání veřejně dostupných informací. Texty právních předpisů jsou úředními díly vyloučenými z autorskoprávní ochrany (§ 3 písm. a) zákona č. 121/2000 Sb.). Autor nástroje nenese odpovědnost za případné porušení podmínek třetích stran koncovými uživateli.

## Co nástroj umí

- **Vyhledávání předpisů** – podle klíčových slov, tématu nebo běžného dotazu (např. `výpovědní doba zaměstnance`, `zbraně a střelivo`, `ručení`).
- **Čtení paragrafů** – vrací doslovné platné znění zadaného paragrafu zákona včetně všech odstavců a písmen.

## Požadavky

- Python 3.10+
- OpenWebUI s podporou nástrojů (Tools)
- Závislosti: `httpx`, `beautifulsoup4`, `pydantic` (viz [`requirements.txt`](./requirements.txt))

## Rychlý start

1. Naklonuj repozitář:
   ```bash
   git clone <repo-url>
   cd openwebui-tool-czech-law
   ```
2. Vytvoř virtuální prostředí:
   ```bash
   python -m venv venv
   ```
3. Nainstaluj závislosti:
   ```bash
   venv\Scripts\pip install -r requirements.txt
   ```
   Na Linuxu/macOS použij `venv/bin/pip install -r requirements.txt`.
4. Importuj nástroj do OpenWebUI (Workspace → Tools → **+** → vlož obsah souboru [`main.py`](./main.py)).

## Konfigurace

Nástroj používá konfigurační ventil (Valve) definovaný v [`main.py`](./main.py):

| Ventil | Typ | Výchozí hodnota | Popis |
| --- | --- | --- | --- |
| `timeout` | `int` | `15` | Timeout v sekundách pro načtení předpisu. |

## Dokumentace

Podrobnější informace najdeš v adresáři [`docs/`](./docs):

- [Architektura systému](./docs/architecture/overview.md)
- [Datové toky](./docs/architecture/data-flow.md)
- [API nástroje](./docs/api/tools.md)
- [Architektonická rozhodnutí (ADR)](./docs/adr/)
- [Příručka pro vývojáře](./docs/setup/development.md)

## Licence

[GNU AGPL-3.0-or-later](./LICENSE) – viz soubor [`LICENSE`](./LICENSE).
