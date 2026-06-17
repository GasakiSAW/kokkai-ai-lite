import pandas as pd
import requests
from io import StringIO

url = "https://www.shugiin.go.jp/internet/itdb_annai.nsf/html/statics/syu/1giin.htm"

r = requests.get(url)
r.encoding = r.apparent_encoding

print("encoding =", r.encoding)

tables = pd.read_html(StringIO(r.text))

print("表の数 =", len(tables))

for i, t in enumerate(tables):
    print("TABLE", i)
    print(t.head())
    print("-" * 50)
