from pathlib import Path

files = [
    Path("templates/index.html"),
    Path("templates/opinion.html")
]

add_options = '''
    <option value="医療">医療</option>
    <option value="年金">年金</option>
    <option value="教育">教育</option>
    <option value="子育て支援">子育て支援</option>
    <option value="外交">外交</option>
    <option value="移民政策">移民政策</option>
    <option value="災害対策">災害対策</option>
'''

for path in files:
    text = path.read_text(encoding="utf-8")

    if 'value="医療"' not in text:
        text = text.replace(
            '<option value="少子化">少子化</option>',
            '<option value="少子化">少子化</option>\n' + add_options
        )

    path.write_text(text, encoding="utf-8")

print("投票項目を追加しました")
