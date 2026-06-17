from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

functions = '''

def load_users():

    try:
        return pd.read_csv(
            "data/users.csv",
            encoding="utf-8-sig"
        )
    except:
        return pd.DataFrame(
            columns=[
                "email",
                "password_hash",
                "is_verified",
                "token"
            ]
        )


def save_users(df):

    df.to_csv(
        "data/users.csv",
        index=False,
        encoding="utf-8-sig"
    )

'''

if "def load_users():" not in text:

    text = text.replace(
        "app.secret_key =",
        functions + "\napp.secret_key ="
    )

path.write_text(text, encoding="utf-8")

print("load_users追加完了")
