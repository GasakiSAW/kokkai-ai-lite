from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "from analysis.unknown_parties import get_unknown_members" not in text:

    text = text.replace(
        "from analysis.party import get_party",
        "from analysis.party import get_party\nfrom analysis.unknown_parties import get_unknown_members"
    )

route = '''

@app.route("/unknown-parties")
def unknown_parties_page():

    default_from, default_until = get_default_dates()

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )

    unknown_members = get_unknown_members(
        speeches
    )

    return render_template(
        "unknown_parties.html",
        unknown_members=unknown_members
    )

'''

if '@app.route("/unknown-parties")' not in text:

    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
