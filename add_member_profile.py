from pathlib import Path

path = Path("templates/member.html")
text = path.read_text(encoding="utf-8")

block = '''

<div class="card">

<h2>議員プロフィール</h2>

{% if member_info %}

<p>政党: {{ member_info.政党 }}</p>
<p>院: {{ member_info.院 }}</p>
<p>選挙区: {{ member_info.選挙区 }}</p>

{% else %}

<p>プロフィール未登録</p>

{% endif %}

</div>

'''

if "議員プロフィール" not in text:
    text = text.replace(
        "<h2>発言一覧</h2>",
        block + "\n<h2>発言一覧</h2>"
    )

path.write_text(text, encoding="utf-8")
