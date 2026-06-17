from pathlib import Path

path = Path("templates/index.html")
text = path.read_text(encoding="utf-8")

form = '''

<div class="card">

<h2>あなたの意見を投票</h2>

<form method="POST" action="/site-vote">

<p>
<label>テーマ:</label>
<select name="target">
    <option value="物価高">物価高</option>
    <option value="減税">減税</option>
    <option value="政治資金">政治資金</option>
    <option value="防衛">防衛</option>
    <option value="少子化">少子化</option>
</select>
</p>

<button name="vote" value="賛成">賛成</button>
<button name="vote" value="反対">反対</button>
<button name="vote" value="中立">中立</button>

</form>

</div>

'''

if 'トップページ投票フォーム' not in text:
    form = '<!-- トップページ投票フォーム -->' + form
    text = text.replace(
        '<form method="get">',
        form + '\n<form method="get">'
    )

path.write_text(text, encoding="utf-8")
