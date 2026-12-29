# 2. Architektura – nástroj jako OpenWebUI Tool

* **Datum:** 2026-12-29
* **Stav:** Accepted

## Kontext a problém

Nástroj má být dostupný přímo v chatu OpenWebUI a má umožnit LLM volání funkcí pro vyhledávání a čtení paragrafů. Bylo třeba zvolit formu integrace, která je v ekosystému OpenWebUI nativní a snadno distribuovatelná.

## Zvažované varianty

1. **Varianta A: Samostatná HTTP služba (mikroslužba)**
   - *Výhody:* nezávislost na OpenWebUI, znovupoužitelnost.
   - *Nevýhody:* nutnost provozu a nasazení další služby, vyšší režie.
2. **Varianta B: OpenWebUI Tool (třída `Tools` s ventilky)**
   - *Výhody:* nativní integrace, distribuce jediným souborem, konfigurace přes Valves.
   - *Nevýhody:* vázanost na běhové prostředí OpenWebUI.
3. **Varianta C: OpenWebUI Pipe**
   - *Výhody:* plná kontrola nad zpracováním zpráv.
   - *Nevýhody:* zbytečně složitá abstrakce pro jednoduché vyhledávací funkce.

## Rozhodnutí

Byla zvolena **Varianta B** – implementace jako OpenWebUI Tool s třídou [`Tools`](../../main.py:17) a konfigurací přes [`Tools.Valves`](../../main.py:19).

Hlavní důvody: nativní podpora volání funkcí v OpenWebUI, distribuce jediným souborem [`main.py`](../../main.py) a jednoduchá konfigurace časového limitu.

## Důsledky

### Pozitivní:

- Snadná instalace (vložení jednoho souboru do Workspace).
- Konfigurace (`timeout`) oddělená od logiky přes Valves.
- Přehledné, samodokumentující docstringy funkcí pro LLM.

### Negativní a kompromisy:

- Funkčnost závisí na konkrétní verzi a chování OpenWebUI.
- Logika i konfigurace sdílejí jeden soubor – při větším rozsahu bude potřeba kód rozdělit do modulů.
