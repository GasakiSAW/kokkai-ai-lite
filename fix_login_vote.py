from pathlib import Path
import re

path = Path("app.py")
text = path.read_text(encoding="utf-8")

new_route = '''
@app.route("/site-vote", methods=["POST"])
def site_vote():

    if "user_email" not in session:
        return redirect("/login")

    user_email = session["user_email"]
    target = request.form.get("target", "")
    vote = request.form.get("vote", "")

    with open(
        "data/site_votes.csv",
        "r",
        encoding="utf-8-sig"
    ) as f:
        rows = list(csv.reader(f))

    for row in rows[1:]:
        if len(row) >= 4 and row[0] == user_email and row[1] == target:
            return "このテーマにはすでに投票済みです。", 400

    with open(
        "data/site_votes.csv",
        "a",
        encoding="utf-8-sig",
        newline=""
    ) as f:
        writer = csv.writer(f)
        writer.writerow([
            user_email,
            target,
            vote,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

    return redirect("/opinion")
'''

pattern = r'@app\.route\("/site-vote", methods=\["POST"\]\)\ndef site_vote\(\):.*?(?=\n@app\.route|\nif __name__ == "__main__":)'

text = re.sub(pattern, new_route + "\n\n", text, flags=re.S)

path.write_text(text, encoding="utf-8")
