from pathlib import Path

path = Path("templates/index.html")
text = path.read_text(encoding="utf-8")

# 既存の参照期間ブロックを削除
text = text.replace(
'''<div class="card">
<h2>参照期間</h2>
<p>{{ from_date }} ～ {{ until_date }}</p>
</div>

''',
''
)

# container直後に追加
text = text.replace(
'<div class="container">',
'''<div class="container">

<div class="card">
<h2>参照期間</h2>
<p>{{ from_date }} ～ {{ until_date }}</p>
</div>
'''
)

path.write_text(text, encoding="utf-8")

print("参照期間をページ上部へ移動しました")
