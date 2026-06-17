from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

route = '''

@app.route("/member/<speaker_name>")
def member_page(speaker_name):

    speeches = fetch_speeches(
        from_date="2024-01-01",
        until_date="2024-12-31"
    )

    member_speeches = [
        s for s in speeches
        if s["speaker"] == speaker_name
    ]

    themes = {}

    for s in member_speeches:

        text = s["speech"]

        if "物価" in text:
            themes["物価"] = themes.get("物価", 0) + 1

        if "少子化" in text:
            themes["少子化"] = themes.get("少子化", 0) + 1

        if "防衛" in text:
            themes["防衛"] = themes.get("防衛", 0) + 1

        if "外交" in text:
            themes["外交"] = themes.get("外交", 0) + 1

    return render_template(
        "member.html",
        speaker_name=speaker_name,
        speeches=member_speeches,
        themes=themes
    )

'''

if '/member/<speaker_name>' not in text:

    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
