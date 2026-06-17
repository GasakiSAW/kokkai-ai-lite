import pandas as pd


def normalize_name(name):

    return (
        str(name)
        .replace("　", "")
        .replace(" ", "")
        .replace("君", "")
        .strip()
    )


def load_members():

    try:
        return pd.read_csv(
            "data/members_all.csv",
            encoding="utf-8-sig"
        )
    except:
        return pd.DataFrame()


def get_member_info(name):

    df = load_members()

    if df.empty:
        return None

    target_name = normalize_name(name)

    df["検索名"] = df["議員名"].apply(normalize_name)

    target = df[
        df["検索名"] == target_name
    ]

    if target.empty:
        return None

    return target.iloc[0].to_dict()
