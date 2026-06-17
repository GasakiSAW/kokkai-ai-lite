from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

old = '''    important_meetings = create_important_meetings(
        speeches
    )

    latest_votes = get_latest_votes()'''

new = '''    important_meetings = create_important_meetings(
        speeches
    )

    news = create_news(speeches)

    latest_votes = get_latest_votes()'''

text = text.replace(old, new)

path.write_text(text, encoding="utf-8")

print("news変数を追加しました")
