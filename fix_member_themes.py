from pathlib import Path
import re

path = Path("app.py")
text = path.read_text(encoding="utf-8")

old = '''    themes = {}

    for s in member_speeches:

        text = s["speech"]

        if "物価" in text:
            themes["物価"] = themes.get("物価", 0) + 1

        if "少子化" in text:
            themes["少子化"] = themes.get("少子化", 0) + 1

        if "防衛" in text:
            themes["防衛"] = themes.get("防衛", 0) + 1

        if "外交" in text:
            themes["外交"] = themes.get("外交", 0) + 1'''

new = '''    theme_keywords = {
        "物価・経済": ["物価", "賃上げ", "賃金", "所得", "減税", "経済", "景気", "消費"],
        "少子化・子育て": ["少子化", "子育て", "出生", "児童", "保育", "教育"],
        "防衛・安全保障": ["防衛", "安全保障", "自衛隊", "ミサイル", "台湾", "中国"],
        "外交": ["外交", "国際", "アメリカ", "米国", "韓国", "中国", "ロシア"],
        "社会保障": ["年金", "医療", "介護", "社会保障", "保険"],
        "政治改革": ["政治資金", "裏金", "改革", "透明", "説明責任"]
    }

    themes = {}

    for s in member_speeches:

        text = s["speech"]

        for theme, keywords in theme_keywords.items():

            for word in keywords:

                if word in text:

                    themes[theme] = themes.get(theme, 0) + 1
                    break'''

text = text.replace(old, new)

path.write_text(text, encoding="utf-8")
