import requests
from bs4 import BeautifulSoup

url = "https://www.sangiin.go.jp/japanese/joho1/kousei/giin/profile/7007006.htm"

r = requests.get(url, timeout=30)
r.encoding = "utf-8"

print(r.status_code)

text = BeautifulSoup(
    r.text,
    "html.parser"
).get_text("\n", strip=True)

print(text[:3000])
