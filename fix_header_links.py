from pathlib import Path
import re

templates = Path("templates")

for path in templates.glob("*.html"):
    text = path.read_text(encoding="utf-8")

    text = re.sub(
        r"<header>.*?</header>",
        '''<header>
    <h1><a href="/">国会監視AI Lite</a></h1>
</header>''',
        text,
        flags=re.S
    )

    path.write_text(text, encoding="utf-8")

print("全HTMLのヘッダーをホームリンク化しました")
