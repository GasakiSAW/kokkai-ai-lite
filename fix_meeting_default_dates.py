from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

old = '''@app.route("/meeting/<path:meeting_name>")
def meeting_page(meeting_name):

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )'''

new = '''@app.route("/meeting/<path:meeting_name>")
def meeting_page(meeting_name):

    default_from, default_until = get_default_dates()

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )'''

text = text.replace(old, new)

path.write_text(text, encoding="utf-8")
