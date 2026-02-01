import httpx
from bs4 import BeautifulSoup
import asyncio
import json

URL = "https://www.biasiswa.online/senarai-penuh-tawaran-biasiswa-lepasan-spm-stpm-dan-diploma/"
HEADERS = {"User-Agent": "Mozilla/5.0"}

async def fetch_html(url):
    async with httpx.AsyncClient(headers=HEADERS, timeout=30.0, follow_redirects=True) as client:
        r = await client.get(url)
        r.raise_for_status()
        return r.text

def parse_biasiswa(html):
    soup = BeautifulSoup(html, "lxml")
    data = []

    rows = soup.find_all("tr")

    for row in rows:
        cols = row.find_all("td")
        if len(cols) < 5:
            continue  # skip header or malformed rows

        # --- Nama Biasiswa ---
        name = cols[1].get_text(" ", strip=True)

        # --- Tarikh Tutup ---
        due_date = cols[3].get_text(strip=True)

        # --- Links ---
        mohon_link = None
        semak_link = None

        for a in cols[4].find_all("a"):
            text = a.get_text(strip=True).lower()
            href = a.get("href")

            if "mohon" in text:
                mohon_link = href
            elif "semak" in text:
                semak_link = href

        # Skip empty rows
        if not name or name == "":
            continue

        data.append({
            "nama_biasiswa": name,
            "tarikh_tutup": due_date,
            "link_mohon": mohon_link,
            "link_semak": semak_link
        })

    return data

async def main():
    html = await fetch_html(URL)
    biasiswa_list = parse_biasiswa(html)

    with open("biasiswa_online.json", "w", encoding="utf-8") as f:
        json.dump(biasiswa_list, f, indent=4, ensure_ascii=False)

    print(f"✅ Saved {len(biasiswa_list)} biasiswa records.")

if __name__ == "__main__":
    asyncio.run(main())
