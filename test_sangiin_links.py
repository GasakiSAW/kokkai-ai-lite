import requests
from bs4 import BeautifulSoup

url = "https://www.sangiin.go.jp/japanese/joho1/kousei/giin/current/giin.htm"

r = requests.get(url, timeout=30)
r.encoding = "utf-8"

soup = BeautifulSoup(r.text, "html.parser")

links = soup.find_all("a")

print("リンク数:", len(links))

for a in links[:50]:
    text = a.get_text(strip=True)
    href = a.get("href", "")
    if text:
        print(text, href)
