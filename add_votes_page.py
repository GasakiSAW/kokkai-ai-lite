from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "from analysis.vote_analysis import get_vote_summary" not in text:
    text = text.replace(
        "from analysis.member_summary import summarize_member",
        "from analysis.member_summary import summarize_member\nfrom analysis.vote_analysis import get_vote_summary"
    )

route = '''

@app.route("/votes")
def votes_page():

    votes = get_vote_summary()

    return render_template(
        "votes.html",
        votes=votes
    )

'''

if "/votes" not in text:
    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
