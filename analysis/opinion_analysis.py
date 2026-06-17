import pandas as pd

def get_opinion_summary():

    try:
        df = pd.read_csv(
            "data/public_opinion.csv",
            encoding="utf-8-sig"
        )
    except:
        return []

    results = []

    for keyword in df["キーワード"].unique():

        target = df[
            df["キーワード"] == keyword
        ]

        agree = len(
            target[target["感情"] == "賛成"]
        )

        oppose = len(
            target[target["感情"] == "反対"]
        )

        total = len(target)

        if total:
            agree_rate = round(
                agree / total * 100,
                1
            )
        else:
            agree_rate = 0

        results.append({
            "keyword": keyword,
            "agree": agree,
            "oppose": oppose,
            "agree_rate": agree_rate,
            "total": total
        })

    return results

