# Příručka pro vývojáře

## Požadavky

- Python 3.10+
- Git
- OpenWebUI (pro nasazení nástroje)

## Instalace vývojového prostředí

1. Naklonuj repozitář a vstupte do něj:
   ```bash
   git clone <repo-url>
   cd openwebui-tool-czech-law
   ```
2. Vytvoř virtuální prostředí:
   ```bash
   python -m venv venv
   ```
3. Aktivuj prostředí:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/macOS:
     ```bash
     source venv/bin/activate
     ```
4. Nainstaluj závislosti:
   ```bash
   pip install -r requirements.txt
   ```

## Lokální testování funkcí

Nástroj je primárně určen k načtení v OpenWebUI, ale jeho funkce lze otestovat i samostatně pomocí `asyncio`:

```python
import asyncio
from main import Tools

async def main():
    t = Tools()
    print(await t.ziskat_paragraf(89, 2012, "51"))

asyncio.run(main())
```

## Struktura repozitáře

```text
.
├── main.py                 # Zdrojový kód nástroje
├── requirements.txt        # Seznam závislostí
├── LICENSE                 # GNU AGPL-3.0
├── README.md               # Vstupní brána do projektu
└── docs/
    ├── architecture/       # Architektura a datové toky
    │   ├── overview.md
    │   └── data-flow.md
    ├── adr/                # Architektonická rozhodnutí
    ├── api/                # Specifikace funkcí nástroje
    │   └── tools.md
    └── setup/              # Průvodci nasazením a vývojem
        └── development.md
```

## Nasazení do OpenWebUI

1. Otevři OpenWebUI → **Workspace** → **Tools**.
2. Klikni na **+** a vytvoř nový nástroj.
3. Vlož celý obsah souboru [`main.py`](../../main.py).
4. Ulož a aktivuj nástroj. Volitelně uprav ventil `timeout`.
