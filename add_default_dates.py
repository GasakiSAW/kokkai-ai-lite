from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "from datetime import datetime, timedelta" not in text:
    text = text.replace(
        "from flask import Flask, render_template, request",
        "from flask import Flask, render_template, request\nfrom datetime import datetime, timedelta"
    )

helper = '''

def get_default_dates():

    today = datetime.today().date()
    from_date = today - timedelta(days=365)

    return str(from_date), str(today)

'''

if "def get_default_dates()" not in text:
    text = text.replace(
        "app = Flask(__name__)",
        "app = Flask(__name__)\n" + helper
    )

path.write_text(text, encoding="utf-8")
