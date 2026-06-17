from pathlib import Path

path = Path("templates/index.html")
text = path.read_text(encoding="utf-8")

block = '''

<div class="card">

<h2>みんなの投票結果</h2>

{% if site_vote_summary %}

<table>
<tr>
<th>テーマ</th>
<th>母数</th>
<th>賛成</th>
<th>反対</th>
<th>中立</th>
<th>賛成率</th>
</tr>

{% for item in site_vote_summary %}
<tr>
<td>{{ item.target }}</td>
<td>{{ item.total }}</td>
<td>{{ item.agree }}</td>
<td>{{ item.oppose }}</td>
<td>{{ item.neutral }}</td>
<td>{{ item.agree_rate }}%</td>
</tr>
{% endfor %}

</table>

{% else %}

<p>まだ投票はありません。</p>

{% endif %}

</div>

'''

if "みんなの投票結果" not in text:
    text = text.replace(
        "<h2>重要度の高い会議</h2>",
        block + "\n<h2>重要度の高い会議</h2>"
    )

path.write_text(text, encoding="utf-8")
