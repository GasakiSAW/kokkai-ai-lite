from pathlib import Path

path = Path("api/kokkai.py")
text = path.read_text(encoding="utf-8")

if "from analysis.party import get_party" not in text:
    text = text.replace(
        "import requests",
        "import requests\nfrom analysis.party import get_party"
    )

text = text.replace(
'''        results.append({
            "speaker": speaker,
            "speech": speech,
            "date": r.get("date", ""),
            "meeting": r.get("nameOfMeeting", "")
        })''',
'''        results.append({
            "speaker": speaker,
            "party": get_party(speaker),
            "speech": speech,
            "date": r.get("date", ""),
            "meeting": r.get("nameOfMeeting", "")
        })'''
)

path.write_text(text, encoding="utf-8")
