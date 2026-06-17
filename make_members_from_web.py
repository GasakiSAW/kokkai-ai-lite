import pandas as pd
import requests
from io import StringIO

url = "https://www.shugiin.go.jp/internet/itdb_annai.nsf/html/statics/syu/1giin.htm"

r = requests.get(url)
r.encoding = r.apparent_encoding

tables = pd.read_html(StringIO(r.text))

df = tables[2]

# 1行目をヘッダーにする
df.columns = df.iloc[0]
df = df.iloc[1:].copy()

# 列名を整理
df = df.rename(columns={
    "氏名": "議員名",
    "会派": "政党",
    "選挙区": "選挙区"
})

df = df[["議員名", "政党", "選挙区"]]

# 名前から「君」を削除
df["議員名"] = df["議員名"].astype(str).str.replace("君", "", regex=False)
df["議員名"] = df["議員名"].str.replace("　", " ", regex=False)
df["議員名"] = df["議員名"].str.strip()

# 会派略称を政党名に変換
party_map = {
    "自民": "自由民主党",
    "立民": "立憲民主党",
    "維新": "日本維新の会",
    "公明": "公明党",
    "国民": "国民民主党",
    "共産": "日本共産党",
    "れ新": "れいわ新選組",
    "参政": "参政党",
    "有志": "有志の会",
    "保守": "日本保守党",
    "無": "無所属"
}

df["政党"] = df["政党"].astype(str).replace(party_map)

df["院"] = "衆議院"

df = df[["議員名", "政党", "院", "選挙区"]]

df.to_csv(
    "data/members.csv",
    index=False,
    encoding="utf-8-sig"
)

print("members.csv を作成しました")
print("件数:", len(df))
print(df.head(10))
