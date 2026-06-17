from pathlib import Path

path = Path("templates/index.html")
text = path.read_text(encoding="utf-8")

block = '''

<div class="card">

<h2>注目議員ランキング</h2>

<ol>

{% for member in trending_members %}

<li>

<a href="/member/{{ member.name }}">
{{ member.name }}
</a>

（発言 {{ member.speech_count }} 回）

</li>

{% endfor %}

</ol>

</div>

'''

if "注目議員ランキング" not in text:

    text = text.replace(
        '<h2>参照期間</h2>',
        block + '\n<h2>参照期間</h2>'
    )

path.write_text(text, encoding="utf-8")
