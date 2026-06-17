import pandas as pd


def load_votes():

    try:
        return pd.read_csv(
            "data/votes.csv",
            encoding="utf-8-sig"
        )
    except:
        return pd.DataFrame()


def get_vote_summary():

    df = load_votes()

    if df.empty:
        return []

    results = []

    for bill in df["議案名"].unique():

        target = df[df["議案名"] == bill]

        agree = len(
            target[target["賛否"] == "賛成"]
        )

        oppose = len(
            target[target["賛否"] == "反対"]
        )

        results.append({
            "bill": bill,
            "agree": agree,
            "oppose": oppose
        })

    return results


def get_vote_detail(bill_name):

    df = load_votes()

    if df.empty:
        return {
            "bill": bill_name,
            "agree_members": [],
            "oppose_members": [],
            "party_summary": []
        }

    target = df[df["議案名"] == bill_name]

    agree_members = (
        target[target["賛否"] == "賛成"]
        .to_dict("records")
    )

    oppose_members = (
        target[target["賛否"] == "反対"]
        .to_dict("records")
    )

    party_summary = []

    for party in target["政党"].unique():

        party_df = target[target["政党"] == party]

        agree = len(
            party_df[party_df["賛否"] == "賛成"]
        )

        oppose = len(
            party_df[party_df["賛否"] == "反対"]
        )

        party_summary.append({
            "party": party,
            "agree": agree,
            "oppose": oppose
        })

    return {
        "bill": bill_name,
        "agree_members": agree_members,
        "oppose_members": oppose_members,
        "party_summary": party_summary
    }


def get_member_votes(member_name):

    df = load_votes()

    if df.empty:
        return []

    target = df[
        df["議員名"] == member_name
    ]

    return target.to_dict("records")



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

