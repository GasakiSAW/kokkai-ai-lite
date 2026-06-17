from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "import csv" not in text:
    text = text.replace(
        "from flask import Flask, render_template, request",
        "from flask import Flask, render_template, request, redirect\nimport csv\nfrom datetime import datetime"
    )

route = '''

@app.route("/site-vote", methods=["POST"])
def site_vote():

    target = request.form.get("target", "")
    vote = request.form.get("vote", "")

    with open(
        "data/site_votes.csv",
        "a",
        encoding="utf-8-sig",
        newline=""
    ) as f:

        writer = csv.writer(f)
        writer.writerow([
            target,
            vote,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

    return redirect("/opinion")

'''

if '@app.route("/site-vote"' not in text:
    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
