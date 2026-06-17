from pathlib import Path

path = Path("analysis/vote_analysis.py")
text = path.read_text(encoding="utf-8")

add = '''

def get_member_votes(member_name):

    df = load_votes()

    if df.empty:
        return []

    target = df[
        df["議員名"] == member_name
    ]

    return target.to_dict("records")

'''

if "def get_member_votes" not in text:
    text += add

path.write_text(text, encoding="utf-8")
