from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

helper = '''

def create_important_meetings(speeches):

    important_words = [
        "物価",
        "賃上げ",
        "少子化",
        "防衛",
        "政治資金",
        "裏金",
        "経済",
        "予算",
        "税",
        "社会保障"
    ]

    meeting_scores = {}

    for i, speech in enumerate(speeches):

        meeting = speech.get("meeting", "不明")
        date = speech.get("date", "")
        text = speech.get("speech", "")

        key = f"{date}｜{meeting}"

        if key not in meeting_scores:
            meeting_scores[key] = {
                "key": key,
                "date": date,
                "meeting": meeting,
                "score": 0,
                "count": 0,
                "first_id": i
            }

        meeting_scores[key]["count"] += 1
        meeting_scores[key]["score"] += 1

        if "本会議" in meeting:
            meeting_scores[key]["score"] += 5

        if "予算委員会" in meeting:
            meeting_scores[key]["score"] += 5

        for word in important_words:
            if word in text:
                meeting_scores[key]["score"] += 2

    ranking = list(meeting_scores.values())

    ranking.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranking[:5]

'''

if "def create_important_meetings" not in text:
    text = text.replace(
        "app = Flask(__name__)",
        "app = Flask(__name__)\n" + helper
    )

text = text.replace(
'''    return render_template(
        "index.html",
        speeches=speeches,
        keyword=keyword,
        from_date=from_date,
        until_date=until_date
    )''',
'''    important_meetings = create_important_meetings(
        speeches
    )

    return render_template(
        "index.html",
        speeches=speeches,
        important_meetings=important_meetings,
        keyword=keyword,
        from_date=from_date,
        until_date=until_date
    )'''
)

path.write_text(text, encoding="utf-8")
