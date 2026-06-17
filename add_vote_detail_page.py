from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "get_vote_detail" not in text:
    text = text.replace(
        "from analysis.vote_analysis import get_vote_summary",
        "from analysis.vote_analysis import get_vote_summary, get_vote_detail"
    )

route = '''

@app.route("/votes/<path:bill_name>")
def vote_detail_page(bill_name):

    detail = get_vote_detail(
        bill_name
    )

    return render_template(
        "vote_detail.html",
        detail=detail
    )

'''

if '@app.route("/votes/<path:bill_name>")' not in text:
    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
