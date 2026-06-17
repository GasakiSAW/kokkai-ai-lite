from pathlib import Path
import re

path = Path("app.py")
text = path.read_text(encoding="utf-8")

new_route = '''
@app.route("/site-vote", methods=["POST"])
def site_vote():

    target = request.form.get("target", "")
    vote = request.form.get("vote", "")

    voted_targets = session.get("voted_targets", [])

    if target in voted_targets:
        return "このテーマにはすでに投票済みです。戻ってください。", 400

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

    voted_targets.append(target)
    session["voted_targets"] = voted_targets

    return redirect("/opinion")
'''

pattern = r'@app\.route\("/site-vote", methods=\["POST"\]\)\ndef site_vote\(\):.*?(?=\n@app\.route|\nif __name__ == "__main__":)'

text = re.sub(pattern, new_route + "\n\n", text, flags=re.S)

path.write_text(text, encoding="utf-8")
