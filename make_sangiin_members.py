import pandas as pd
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE = "https://www.sangiin.go.jp/japanese/joho1/kousei/giin/221/giin.htm"

r = requests.get(BASE, timeout=30)
r.encoding = "utf-8"

soup = BeautifulSoup(r.text, "html.parser")

rows = []

for a in soup.find_all("a"):

    name = a.get_text(strip=True)
    href = a.get("href", "")

    if "../profile/" not in href:
        continue

    name = name.replace("　", " ").strip()

    # 別名表記 [ ] を削除
    if "[" in name:
        name = name.split("[")[0].strip()

    profile_url = urljoin(BASE, href)

    pr = requests.get(profile_url, timeout=30)
    pr.encoding = "utf-8"

    psoup = BeautifulSoup(pr.text, "html.parser")
    text = psoup.get_text("\n", strip=True)

    party = "不明"
    district = "不明"

    lines = [x.strip() for x in text.split("\n") if x.strip()]

    for i, line in enumerate(lines):

        if line in ["会派", "所属会派"] and i + 1 < len(lines):
            party = lines[i + 1]

        if line in ["選挙区", "選挙区等"] and i + 1 < len(lines):
            district = lines[i + 1]

    rows.append({
        "議員名": name,
        "政党": party,
        "院": "参議院",
        "選挙区": district
    })

df = pd.DataFrame(rows)

df = df.drop_duplicates(subset=["議員名"])

df.to_csv(
    "data/sangiin_members.csv",
    index=False,
    encoding="utf-8-sig"
)

print("参議院CSV作成完了")
print("件数:", len(df))
print(df.head(20))
