from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

text = text.replace(
    "from analysis.vote_analysis import get_vote_summary, get_vote_detail, get_member_votes",
    "from analysis.vote_analysis import get_vote_summary, get_vote_detail, get_member_votes, get_latest_votes"
)

old = '''    return render_template(
        "index.html",
        speeches=speeches,
        important_meetings=important_meetings,
        keyword=keyword,
        from_date=from_date,
        until_date=until_date
    )'''

new = '''    latest_votes = get_latest_votes()

    return render_template(
        "index.html",
        speeches=speeches,
        important_meetings=important_meetings,
        latest_votes=latest_votes,
        keyword=keyword,
        from_date=from_date,
        until_date=until_date
    )'''

text = text.replace(old, new)

path.write_text(text, encoding="utf-8")
