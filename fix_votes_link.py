from pathlib import Path
import re

path = Path("templates/index.html")
text = path.read_text(encoding="utf-8")

# 連続して重複した採決結果リンクを1つに整理
pattern = r'(<a class="button" href="/votes">\s*採決結果を見る\s*</a>\s*)+'
replacement = '<a class="button" href="/votes">採決結果を見る</a>`n'

text = re.sub(pattern, replacement, text)

# 誤字修正
text = text.replace("採血結果を見る", "採決結果を見る")

path.write_text(text, encoding="utf-8")

print("採決結果リンクを整理しました")
