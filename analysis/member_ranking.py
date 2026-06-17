from analysis.vote_analysis import get_member_votes


def create_member_ranking(speeches):

    members = {}

    for speech in speeches:

        name = speech.get("speaker", "")

        if not name:
            continue

        if name not in members:
            members[name] = {
                "name": name,
                "speech_count": 0
            }

        members[name]["speech_count"] += 1

    results = []

    max_speech = max(
        [m["speech_count"] for m in members.values()],
        default=1
    )

    for name, data in members.items():

        votes = get_member_votes(name)

        vote_count = len(votes)

        agree_count = len(
            [v for v in votes if v["賛否"] == "賛成"]
        )

        oppose_count = len(
            [v for v in votes if v["賛否"] == "反対"]
        )

        if vote_count:
            agree_rate = round(
                agree_count / vote_count * 100,
                1
            )
        else:
            agree_rate = 0

        speech_score = round(
            data["speech_count"] / max_speech * 50,
            1
        )

        vote_score = min(
            vote_count * 5,
            30
        )

        balance_score = 20

        total_score = round(
            speech_score + vote_score + balance_score,
            1
        )

        results.append({
            "name": name,
            "speech_count": data["speech_count"],
            "vote_count": vote_count,
            "agree_count": agree_count,
            "oppose_count": oppose_count,
            "agree_rate": agree_rate,
            "score": total_score
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results
