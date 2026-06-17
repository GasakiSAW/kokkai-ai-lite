from analysis.ai import analyze_speech


def summarize_member(member_speeches):

    text = ""

    for speech in member_speeches[:20]:
        text += speech["speech"][:500]
        text += "\n"

    if not text:
        return {
            "summary": "発言がありません",
            "claim": "",
            "reason": "",
            "theme": "",
            "important_points": [],
            "fact_check_points": []
        }

    return analyze_speech(text)
