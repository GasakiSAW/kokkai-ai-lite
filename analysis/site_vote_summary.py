import pandas as pd


def get_site_vote_summary():

    try:
        df = pd.read_csv(
            "data/site_votes.csv",
            encoding="utf-8-sig"
        )
    except:
        return []

    if df.empty:
        return []

    results = []

    for target in df["対象"].unique():

        target_df = df[df["対象"] == target]

        agree = len(target_df[target_df["投票"] == "賛成"])
        oppose = len(target_df[target_df["投票"] == "反対"])
        neutral = len(target_df[target_df["投票"] == "中立"])
        total = len(target_df)

        if total:
            agree_rate = round(agree / total * 100, 1)
            oppose_rate = round(oppose / total * 100, 1)
            neutral_rate = round(neutral / total * 100, 1)
        else:
            agree_rate = 0
            oppose_rate = 0
            neutral_rate = 0

        results.append({
            "target": target,
            "total": total,
            "agree": agree,
            "oppose": oppose,
            "neutral": neutral,
            "agree_rate": agree_rate,
            "oppose_rate": oppose_rate,
            "neutral_rate": neutral_rate
        })

    return results
