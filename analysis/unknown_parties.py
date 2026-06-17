from analysis.party import get_party

def get_unknown_members(speeches):

    result = set()

    for speech in speeches:

        speaker = speech.get(
            "speaker",
            ""
        )

        if not speaker:
            continue

        if get_party(speaker) == "不明":
            result.add(speaker)

    return sorted(list(result))
