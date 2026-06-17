import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE = "https://www.sangiin.go.jp/japanese/joho1/kousei/giin/221/giin.htm"

r = requests.get(BASE, timeout=30)
r.encoding = "utf-8"

soup = BeautifulSoup(r.text, "html.parser")

count = 0

for a in soup.find_all("a"):

    href = a.get("href","")

    if "../profile/" not in href:
        continue

    count += 1

    print(count, a.get_text(strip=True))

    if count >= 10:
        break
