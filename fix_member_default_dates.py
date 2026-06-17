from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

old = '''@app.route("/member/<speaker_name>")
def member_page(speaker_name):

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )'''

new = '''@app.route("/member/<speaker_name>")
def member_page(speaker_name):

    default_from, default_until = get_default_dates()

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )'''

text = text.replace(old, new)

path.write_text(text, encoding="utf-8")
