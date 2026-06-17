from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "generate_password_hash" not in text:
    text = text.replace(
        "import csv",
        "import csv\nimport secrets\nimport pandas as pd\nfrom werkzeug.security import generate_password_hash, check_password_hash"
    )

routes = '''

def load_users():

    try:
        return pd.read_csv("data/users.csv", encoding="utf-8-sig")
    except:
        return pd.DataFrame(columns=["email", "password_hash", "is_verified", "token"])


def save_users(df):

    df.to_csv("data/users.csv", index=False, encoding="utf-8-sig")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        email = request.form.get("email", "")
        password = request.form.get("password", "")

        users = load_users()

        if email in users["email"].astype(str).values:
            return "すでに登録されています。", 400

        token = secrets.token_urlsafe(24)

        new_user = {
            "email": email,
            "password_hash": generate_password_hash(password),
            "is_verified": "0",
            "token": token
        }

        users = pd.concat([users, pd.DataFrame([new_user])], ignore_index=True)
        save_users(users)

        verify_url = f"/verify/{token}"

        return render_template(
            "verify_notice.html",
            email=email,
            verify_url=verify_url
        )

    return render_template("register.html")


@app.route("/verify/<token>")
def verify_email(token):

    users = load_users()

    mask = users["token"].astype(str) == token

    if not mask.any():
        return "認証リンクが無効です。", 404

    users.loc[mask, "is_verified"] = "1"
    save_users(users)

    return "メール認証が完了しました。ログインしてください。"


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "")
        password = request.form.get("password", "")

        users = load_users()

        target = users[users["email"].astype(str) == email]

        if target.empty:
            return "メールアドレスまたはパスワードが違います。", 400

        user = target.iloc[0]

        if str(user["is_verified"]) != "1":
            return "メール認証が完了していません。", 403

        if not check_password_hash(str(user["password_hash"]), password):
            return "メールアドレスまたはパスワードが違います。", 400

        session["user_email"] = email

        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.pop("user_email", None)

    return redirect("/")

'''

if '@app.route("/register"' not in text:
    text = text.replace(
        '\nif __name__ == "__main__":',
        routes + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
