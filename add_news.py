from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "from analysis.news import create_news" not in text:
    text = text.replace(
        "from analysis.member_ranking import create_member_ranking",
        "from analysis.member_ranking import create_member_ranking\nfrom analysis.news import create_news"
    )

text = text.replace(
    "site_vote_summary = get_site_vote_summary()",
    "site_vote_summary = get_site_vote_summary()\n    news = create_news(speeches)"
)

text = text.replace(
    "site_vote_summary=site_vote_summary,",
    "site_vote_summary=site_vote_summary,\n        news=news,"
)

path.write_text(text, encoding="utf-8")
