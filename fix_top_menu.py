from pathlib import Path

path = Path("templates/index.html")

text = path.read_text(encoding="utf-8")

start = text.find('<div class="container">')

if start >= 0:
    before = text[:start + len('<div class="container">')]

    after = text[start + len('<div class="container">'):]

    buttons = '''

<p>
<a class="button" href="/votes">採決結果</a>

<a class="button" href="/opinion" style="margin-left:10px;">
世論分析
</a>

<a class="button" href="/comparison" style="margin-left:10px;">
世論・採決比較
</a>
</p>

'''

    import re

    after = re.sub(
        r'^.*?<form',
        buttons + '<form',
        after,
        flags=re.S
    )

    text = before + after

path.write_text(text, encoding="utf-8")

print("トップメニュー修正完了")
