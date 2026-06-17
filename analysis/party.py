import pandas as pd


def get_member_party_map():

    try:
        df = pd.read_csv(
            "data/member_party.csv",
            encoding="utf-8-sig"
        )
    except:
        return {}

    result = {}

    for _, row in df.iterrows():
        result[str(row["議員名"])] = str(row["政党"])

    return result


def get_party(member_name):

    party_map = get_member_party_map()

    return party_map.get(member_name, "不明")
