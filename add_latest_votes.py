from pathlib import Path

path = Path("analysis/vote_analysis.py")
text = path.read_text(encoding="utf-8")

add = '''

def get_latest_votes(limit=5):

    df = load_votes()

    if df.empty:
        return []

    if "日付" in df.columns:
        df = df.sort_values(
            by="日付",
            ascending=False
        )

    results = []

    for bill in df["議案名"].unique():

        target = df[
            df["議案名"] == bill
        ]

        agree = len(
            target[target["賛否"] == "賛成"]
        )

        oppose = len(
            target[target["賛否"] == "反対"]
        )

        date = ""

        if "日付" in target.columns:
            date = str(target.iloc[0]["日付"])

        house = ""

        if "院" in target.columns:
            house = str(target.iloc[0]["院"])

        results.append({
            "bill": bill,
            "date": date,
            "house": house,
            "agree": agree,
            "oppose": oppose
        })

        if len(results) >= limit:
            break

    return results

'''

if "def get_latest_votes" not in text:
    text += add

path.write_text(text, encoding="utf-8")
