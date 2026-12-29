"""
title: Zákony ČR (Zákony pro lidi)
author: Vlčák
version: 2.2.0
description: Nástroj pro vyhledávání předpisů podle tématu a čtení konkrétních paragrafů z portálu ZakonyProLidi.cz
requirements: httpx, beautifulsoup4
"""

import re
import urllib.parse
from typing import Optional
from bs4 import BeautifulSoup
import httpx
from pydantic import BaseModel, Field


class Tools:

    class Valves(BaseModel):
        timeout: int = Field(
            default=15,
            description="Timeout v sekundách pro načtení předpisu",
        )

    def __init__(self):
        self.valves = self.Valves()
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                " (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
            ),
            "Accept": (
                "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
            ),
            "Accept-Language": "cs,en;q=0.9",
        }

    async def vyhledat_predpisy_a_paragrafy(self, dotaz: str) -> str:
        """Vyhledá předpisy a konkrétní paragrafy na portálu ZakonyProLidi.cz
        podle klíčových slov, tématu nebo běžného dotazu.

        Použij tento nástroj VŽDY, když uživatel nezná přesné číslo zákona,
        nebo když hledáš, který zákon či paragraf danou problematiku upravuje.

        :param dotaz: Hledaný výraz nebo téma (např. 'výpovědní doba
            zaměstnance', 'zbraně a střelivo', 'ručení').
        :return: Seznam nalezených zákonů s jejich čísly, lety a úryvky
            relevantních paragrafů.
        """
        encoded_query = urllib.parse.quote_plus(dotaz)
        url = f"https://www.zakonyprolidi.cz/hledani?q={encoded_query}"

        try:
            async with httpx.AsyncClient(
                verify=False, timeout=self.valves.timeout, follow_redirects=True
            ) as client:
                res = await client.get(url, headers=self.headers)
                if res.status_code != 200:
                    return f"Chyba při vyhledávání: HTTP {res.status_code}"

                soup = BeautifulSoup(res.text, "html.parser")
                results = []

                # Procházíme výsledky hledání na ZakonyProLidi
                items = soup.find_all("div", class_="search-result") or soup.find_all("li", class_="result")

                if not items:
                    # Fallback na obecnější kontejnery výsledků
                    main_content = soup.find("div", class_="content") or soup
                    links = main_content.find_all("a", href=re.compile(r"^/cs/\d{4}-\d+"))
                    for a in links[:5]:
                        href = a.get("href", "")
                        match = re.search(r"/cs/(\d{4})-(\d+)(#p(\d+))?", href)
                        if match:
                            rok, cislo, _, para = match.groups()
                            title = a.get_text().strip()
                            para_info = f", § {para}" if para else ""
                            results.append(
                                f"- **Zákon č. {cislo}/{rok} Sb.**{para_info}: {title} (URL: https://www.zakonyprolidi.cz{href})"
                            )

                for item in items[:5]:
                    link = item.find("a", href=re.compile(r"^/cs/\d{4}-\d+"))
                    if not link:
                        continue
                    href = link.get("href", "")
                    title = link.get_text().strip()
                    snippet = item.find("div", class_="snippet") or item.find("p")
                    snippet_text = snippet.get_text().strip() if snippet else ""

                    match = re.search(r"/cs/(\d{4})-(\d+)(#p(\d+))?", href)
                    if match:
                        rok, cislo, _, para = match.groups()
                        para_str = f" (§ {para})" if para else ""
                        entry = f"- **Zákon č. {cislo}/{rok} Sb.**{para_str} – {title}"
                        if snippet_text:
                            entry += f"\n  *Úryvek:* {snippet_text[:180]}..."
                        results.append(entry)

                if not results:
                    return f"Pro dotaz '{dotaz}' nebyly na portálu ZakonyProLidi.cz nalezeny žádné přímé předpisy."

                return (
                    f"**Výsledky vyhledávání pro: '{dotaz}':**\n\n"
                    + "\n\n".join(results)
                    + "\n\n*Pokud potřebuješ doslovné plné znění konkrétního paragrafu, zavolej funkci 'ziskat_paragraf'.*"
                )

        except Exception as e:
            return f"Chyba při vyhledávání: {str(e)}"

    async def ziskat_paragraf(
        self, cislo_zakona: int, rok_zakona: int, paragraf: str
    ) -> str:
        """Získá přesné a platné znění konkrétního paragrafu ze zadaného zákona ČR.

        :param cislo_zakona: Číslo předpisu (např. 89).
        :param rok_zakona: Rok vyhlášení (např. 2012).
        :param paragraf: Číslo paragrafu (např. '1', '51', '255a').
        :return: Přesné doslovné znění paragrafu včetně všech jeho odstavců a písmen.
        """
        clean_para = str(paragraf).replace("§", "").strip()
        url = f"https://www.zakonyprolidi.cz/cs/{rok_zakona}-{cislo_zakona}"

        try:
            async with httpx.AsyncClient(
                verify=False, timeout=self.valves.timeout, follow_redirects=True
            ) as client:
                res = await client.get(url, headers=self.headers)
                if res.status_code == 404:
                    return f"Zákon č. {cislo_zakona}/{rok_zakona} Sb. nebyl nalezen na {url}."
                if res.status_code != 200:
                    return f"Chyba při načítání zákona: HTTP {res.status_code}"

                soup = BeautifulSoup(res.text, "html.parser")

                anchor = soup.find(id=f"p{clean_para}") or soup.find(
                    "a", attrs={"name": f"p{clean_para}"}
                )

                collected_blocks = []

                if anchor:
                    curr = (
                        anchor
                        if anchor.name in ["p", "div", "tr"]
                        else anchor.find_parent(["p", "div", "tr"])
                    )

                    while curr:
                        if curr != anchor and curr != anchor.parent:
                            sub_anchors = curr.find_all(
                                ["a", "div", "p"], id=re.compile(r"^p\d+")
                            )
                            if sub_anchors and not any(
                                a.get("id") == f"p{clean_para}"
                                for a in sub_anchors
                            ):
                                break
                            text_check = curr.get_text().strip()
                            if (
                                re.match(r"^§\s*\d+", text_check)
                                and f"§ {clean_para}" not in text_check
                            ):
                                break

                        text = curr.get_text(separator=" ").strip()
                        if text:
                            cleaned_line = " ".join(text.split())
                            if (
                                not collected_blocks
                                or collected_blocks[-1] != cleaned_line
                            ):
                                collected_blocks.append(cleaned_line)

                        curr = curr.find_next_sibling(["p", "div", "tr"])
                        if len(collected_blocks) > 30:
                            break

                if not collected_blocks:
                    pattern = re.compile(rf"^§\s*{re.escape(clean_para)}(\s|$)")
                    for el in soup.find_all(["p", "div", "h3", "h4"]):
                        txt = el.get_text().strip()
                        if pattern.search(txt):
                            collected_blocks.append(" ".join(txt.split()))
                            curr = el.find_next_sibling(["p", "div"])
                            while curr and not re.match(
                                r"^§\s*\d+", curr.get_text().strip()
                            ):
                                c_txt = curr.get_text().strip()
                                if c_txt:
                                    collected_blocks.append(" ".join(c_txt.split()))
                                curr = curr.find_next_sibling(["p", "div"])
                            break

                if not collected_blocks:
                    return f"Paragraf § {clean_para} v zákoně č. {cislo_zakona}/{rok_zakona} Sb. nebyl nalezen."

                vysledny_text = "\n\n".join(collected_blocks)
                return (
                    f"**Platné znění § {clean_para} (zákon č. {cislo_zakona}/{rok_zakona} Sb.):**\n\n"
                    f"{vysledny_text}\n\n*Zdroj: {url}#p{clean_para}*"
                )

        except Exception as e:
            return f"Chyba při stahování ze ZakonyProLidi.cz: {str(e)}"