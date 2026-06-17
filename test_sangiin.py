import pandas as pd
import requests
from io import StringIO

url = "https://www.sangiin.go.jp/japanese/joho1/kousei/giin/current/giin.htm"

r = requests.get(url, timeout=30)
r.encoding = r.apparent_encoding

print("status =", r.status_code)
print("encoding =", r.encoding)

tables = pd.read_html(StringIO(r.text))

print("表の数 =", len(tables))

for i, t in enumerate(tables):
    print("=" * 50)
    print("TABLE", i)
    print(t.head())
