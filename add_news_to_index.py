from pathlib import Path

path = Path("templates/index.html")
text = path.read_text(encoding="utf-8")

block = '''

<div class="card">

<h2>今日の国会ニュース</h2>

<ul>

{% for item in news %}

<li>{{ item }}</li>

{% endfor %}

</ul>

</div>

'''

if "今日の国会ニュース" not in text:

    text = text.replace(
        '<div class="card">\n<h2>参照期間</h2>',
        block + '\n<div class="card">\n<h2>参照期間</h2>'
    )

path.write_text(text, encoding="utf-8")
