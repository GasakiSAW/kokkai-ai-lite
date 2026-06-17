from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

route = '''

@app.route("/party/<party_name>")
def party_page(party_name):

    import pandas as pd

    try:
        members = pd.read_csv(
            "data/members_all.csv",
            encoding="utf-8-sig"
        )
    except:
        members = pd.DataFrame()

    party_members = members[
        members["政党"] == party_name
    ]

    return render_template(
        "party.html",
        party_name=party_name,
        party_members=party_members.to_dict("records")
    )

'''

if '@app.route("/party/<party_name>")' not in text:
    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
