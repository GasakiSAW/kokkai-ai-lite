from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "get_member_votes" not in text:
    text = text.replace(
        "from analysis.vote_analysis import get_vote_summary, get_vote_detail",
        "from analysis.vote_analysis import get_vote_summary, get_vote_detail, get_member_votes"
    )

old = '''    member_summary = summarize_member(
        member_speeches
    )'''

new = '''    member_summary = summarize_member(
        member_speeches
    )

    votes = get_member_votes(
        speaker_name
    )

    agree_count = len(
        [v for v in votes if v["賛否"] == "賛成"]
    )

    oppose_count = len(
        [v for v in votes if v["賛否"] == "反対"]
    )

    total_votes = len(votes)

    if total_votes:
        agree_rate = round(
            agree_count / total_votes * 100,
            1
        )
    else:
        agree_rate = 0'''

text = text.replace(old, new)

old2 = '''        themes=themes,
        member_summary=member_summary
    )'''

new2 = '''        themes=themes,
        member_summary=member_summary,
        votes=votes,
        agree_rate=agree_rate,
        agree_count=agree_count,
        oppose_count=oppose_count
    )'''

text = text.replace(old2, new2)

path.write_text(text, encoding="utf-8")
