from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

route = '''

@app.route("/meeting/<path:meeting_name>")
def meeting_page(meeting_name):

    speeches = fetch_speeches(
        from_date="2024-01-01",
        until_date="2024-12-31"
    )

    meeting_speeches = []

    for i, speech in enumerate(speeches):

        if speech.get("meeting","") == meeting_name:

            speech["id"] = i

            meeting_speeches.append(
                speech
            )

    return render_template(
        "meeting.html",
        meeting_name=meeting_name,
        speeches=meeting_speeches
    )

'''

if '/meeting/<path:meeting_name>' not in text:

    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(
    text,
    encoding="utf-8"
)
