from collections import Counter

def get_trending_members(speeches, limit=10):

    counter = Counter()

    for speech in speeches:

        speaker = speech.get(
            "speaker",
            ""
        )

        if speaker:
            counter[speaker] += 1

    results = []

    for name, count in counter.most_common(limit):

        results.append({
            "name": name,
            "speech_count": count
        })

    return results
