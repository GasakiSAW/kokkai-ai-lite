import requests
from analysis.party import get_party


def is_noise_speech(speaker, speech):

    noise_words = [
        "これより会議を開きます",
        "休憩いたします",
        "再開いたします",
        "散会いたします",
        "起立願います",
        "異議なしと認めます",
        "委員会の閉会中審査",
        "――――",
        "◇"
    ]

    noise_speakers = [
        "議長",
        "副議長",
        "委員長",
        "会議録情報"
    ]

    if not speech:
        return True

    if len(speech) < 100:
        return True

    for word in noise_words:
        if word in speech:
            return True

    for word in noise_speakers:
        if word in speaker:
            return True

    return False


def fetch_speeches(
    from_date="2024-01-01",
    until_date="2024-12-31",
    keyword=""
):

    url = "https://kokkai.ndl.go.jp/api/speech"

    params = {
        "from": from_date,
        "until": until_date,
        "recordPacking": "json",
        "maximumRecords": 100
    }

    if keyword:
        params["any"] = keyword

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    try:
        data = response.json()
    except:
        return []

    records = data.get("speechRecord", [])

    results = []

    for r in records:
        speaker = r.get("speaker", "")
        speech = r.get("speech", "")

        if is_noise_speech(speaker, speech):
            continue

        results.append({
            "speaker": speaker,
            "party": get_party(speaker),
            "speech": speech,
            "date": r.get("date", ""),
            "meeting": r.get("nameOfMeeting", "")
        })

    return results
