import pandas as pd

shu = pd.read_csv(
    "data/members.csv",
    encoding="utf-8-sig"
)

san = pd.read_csv(
    "data/sangiin_members.csv",
    encoding="utf-8-sig"
)

all_members = pd.concat(
    [shu, san],
    ignore_index=True
)

all_members = all_members.drop_duplicates(
    subset=["議員名"]
)

all_members = all_members.sort_values(
    "議員名"
)

all_members.to_csv(
    "data/members_all.csv",
    index=False,
    encoding="utf-8-sig"
)

print("統合完了")
print("総議員数:", len(all_members))
print(all_members.head(20))
