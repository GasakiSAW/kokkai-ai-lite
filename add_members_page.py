from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "from analysis.member_ranking import create_member_ranking" not in text:
    text = text.replace(
        "from analysis.site_vote_summary import get_site_vote_summary",
        "from analysis.site_vote_summary import get_site_vote_summary`nfrom analysis.member_ranking import create_member_ranking"
    )

route = '''

@app.route("/members")
def members_page():

    default_from, default_until = get_default_dates()

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )

    ranking = create_member_ranking(
        speeches
    )

    return render_template(
        "members.html",
        ranking=ranking
    )

'''

if '@app.route("/members")' not in text:
    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
