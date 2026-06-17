from pathlib import Path

path = Path("templates/member.html")
text = path.read_text(encoding="utf-8")

insert = '''

<div class="card">

<h2>採決履歴</h2>

<p>
賛成率: {{ agree_rate }}%
</p>

<p>
賛成: {{ agree_count }}
反対: {{ oppose_count }}
</p>

<table>

<tr>
<th>議案</th>
<th>賛否</th>
<th>院</th>
</tr>

{% for vote in votes %}

<tr>
<td>{{ vote.議案名 }}</td>
<td>{{ vote.賛否 }}</td>
<td>{{ vote.院 }}</td>
</tr>

{% endfor %}

</table>

</div>

'''

if "採決履歴" not in text:
    text = text.replace(
        '</div>\n\n</body>',
        insert + '\n</div>\n\n</body>'
    )

path.write_text(text, encoding="utf-8")
