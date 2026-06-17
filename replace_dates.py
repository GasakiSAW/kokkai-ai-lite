from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

text = text.replace(
    'from_date = request.args.get("from_date", "2024-01-01")',
    'default_from, default_until = get_default_dates()\n    from_date = request.args.get("from_date", default_from)'
)

text = text.replace(
    'until_date = request.args.get("until_date", "2024-12-31")',
    'until_date = request.args.get("until_date", default_until)'
)

text = text.replace(
    'from_date="2024-01-01",\n        until_date="2024-12-31"',
    'from_date=default_from,\n        until_date=default_until'
)

path.write_text(text, encoding="utf-8")
