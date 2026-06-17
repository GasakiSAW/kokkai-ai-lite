from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

old = '''    member_speeches = [
        s for s in speeches
        if s["speaker"] == speaker_name
    ]'''

new = '''    member_speeches = []

    for i, s in enumerate(speeches):
        if s["speaker"] == speaker_name:
            s["id"] = i
            member_speeches.append(s)'''

text = text.replace(old, new)

path.write_text(text, encoding="utf-8")
