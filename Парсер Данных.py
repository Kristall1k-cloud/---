import json
import httpx
from bs4 import BeautifulSoup
import playwright

url = "https://toscrape.com"
response = httpx.get(url)
soup = BeautifulSoup(response.text, "html.parser")

print("Статус-код:", response.status_code)
print("Длина HTML:", len(response.text))

parsed_data = []

sections = soup.find_all("div", class_="row")

for item in sections:
    title_tag = item.find("h2")
    desc_tag = item.find("p")
    link_tag = item.find("a")
    
    if title_tag:
        parsed_data.append({
            "section": title_tag.get_text(strip=True),
            "description": desc_tag.get_text(strip=True) if desc_tag else "",
            "link": link_tag.get("href") if link_tag else ""
        })

with open("parser.json", "w", encoding="utf-8") as f:
    json.dump(parsed_data, f, ensure_ascii=False, indent=4)

print(f"Успешно сохранено записей: {len(parsed_data)}")
