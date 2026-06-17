from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "from analysis.opinion_analysis import get_opinion_summary" not in text:
    text = text.replace(
        "from analysis.vote_analysis import get_vote_summary, get_vote_detail, get_member_votes",
        "from analysis.vote_analysis import get_vote_summary, get_vote_detail, get_member_votes\nfrom analysis.opinion_analysis import get_opinion_summary"
    )

route = '''

@app.route("/opinion")
def opinion_page():

    opinions = get_opinion_summary()

    return render_template(
        "opinion.html",
        opinions=opinions
    )

'''

if '@app.route("/opinion")' not in text:
    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
