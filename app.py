from flask import Flask, render_template, request, redirect, session
import csv
import pandas as pd
import secrets
import pandas as pd
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from datetime import datetime, timedelta

from api.kokkai import fetch_speeches
from analysis.ai import analyze_speech
from analysis.member_summary import summarize_member
from analysis.vote_analysis import get_vote_summary, get_vote_detail, get_member_votes, get_latest_votes
from analysis.opinion_analysis import get_opinion_summary
from analysis.site_vote_summary import get_site_vote_summary
from analysis.member_ranking import create_member_ranking
from analysis.news import create_news
from analysis.party import get_party
from analysis.member_info import get_member_info
from analysis.unknown_parties import get_unknown_members
from analysis.trending_members import get_trending_members
from analysis.comparison_analysis import get_public_comparison
from analysis.comparison_analysis import get_public_comparison

app = Flask(__name__)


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


app.secret_key = "kokkai-ai-lite-secret-key"


def get_default_dates():

    today = datetime.today().date()
    from_date = today - timedelta(days=365)

    return str(from_date), str(today)




def create_important_meetings(speeches):

    important_words = [
        "物価",
        "賃上げ",
        "少子化",
        "防衛",
        "政治資金",
        "裏金",
        "経済",
        "予算",
        "税",
        "社会保障"
    ]

    meeting_scores = {}

    for i, speech in enumerate(speeches):

        meeting = speech.get("meeting", "不明")
        date = speech.get("date", "")
        text = speech.get("speech", "")

        key = f"{date}｜{meeting}"

        if key not in meeting_scores:
            meeting_scores[key] = {
                "key": key,
                "date": date,
                "meeting": meeting,
                "score": 0,
                "count": 0,
                "first_id": i
            }

        meeting_scores[key]["count"] += 1
        meeting_scores[key]["score"] += 1

        if "本会議" in meeting:
            meeting_scores[key]["score"] += 5

        if "予算委員会" in meeting:
            meeting_scores[key]["score"] += 5

        for word in important_words:
            if word in text:
                meeting_scores[key]["score"] += 2

    ranking = list(meeting_scores.values())

    ranking.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranking[:5]




@app.route("/")
def index():
    keyword = request.args.get("keyword", "")
    default_from, default_until = get_default_dates()
    from_date = request.args.get("from_date", default_from)
    until_date = request.args.get("until_date", default_until)

    site_vote_summary = get_site_vote_summary()

    speeches = fetch_speeches(
        from_date=from_date,
        until_date=until_date,
        keyword=keyword
    )

    important_meetings = create_important_meetings(
        speeches
    )

    news = create_news(speeches)

    trending_members = get_trending_members(
        speeches
    )

    latest_votes = get_latest_votes()

    return render_template(
        "index.html",
        speeches=speeches,
        important_meetings=important_meetings,
        site_vote_summary=site_vote_summary,
        news=news,
        trending_members=trending_members,
        latest_votes=latest_votes,
        keyword=keyword,
        from_date=from_date,
        until_date=until_date
    )


@app.route("/speech/<int:speech_id>")
def speech_detail(speech_id):
    keyword = request.args.get("keyword", "")
    default_from, default_until = get_default_dates()
    from_date = request.args.get("from_date", default_from)
    until_date = request.args.get("until_date", default_until)

    site_vote_summary = get_site_vote_summary()

    speeches = fetch_speeches(
        from_date=from_date,
        until_date=until_date,
        keyword=keyword
    )

    if speech_id < 0 or speech_id >= len(speeches):
        return "発言が見つかりません", 404

    speech = speeches[speech_id]

    return render_template(
        "speech.html",
        speech=speech,
        speech_id=speech_id,
        keyword=keyword,
        from_date=from_date,
        until_date=until_date
    )


@app.route("/analyze/<int:speech_id>")
def analyze_page(speech_id):
    keyword = request.args.get("keyword", "")
    default_from, default_until = get_default_dates()
    from_date = request.args.get("from_date", default_from)
    until_date = request.args.get("until_date", default_until)

    site_vote_summary = get_site_vote_summary()

    speeches = fetch_speeches(
        from_date=from_date,
        until_date=until_date,
        keyword=keyword
    )

    if speech_id < 0 or speech_id >= len(speeches):
        return "発言が見つかりません", 404

    speech = speeches[speech_id]

    result = analyze_speech(
        speech.get("speech", "")
    )

    return render_template(
        "analysis.html",
        speech=speech,
        result=result,
        speech_id=speech_id,
        keyword=keyword,
        from_date=from_date,
        until_date=until_date
    )



@app.route("/member/<speaker_name>")
def member_page(speaker_name):

    default_from, default_until = get_default_dates()

    site_vote_summary = get_site_vote_summary()

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )

    member_speeches = []

    for i, s in enumerate(speeches):
        if s["speaker"] == speaker_name:
            s["id"] = i
            member_speeches.append(s)

    theme_keywords = {
        "物価・経済": ["物価", "賃上げ", "賃金", "所得", "減税", "経済", "景気", "消費"],
        "少子化・子育て": ["少子化", "子育て", "出生", "児童", "保育", "教育"],
        "防衛・安全保障": ["防衛", "安全保障", "自衛隊", "ミサイル", "台湾", "中国"],
        "外交": ["外交", "国際", "アメリカ", "米国", "韓国", "中国", "ロシア"],
        "社会保障": ["年金", "医療", "介護", "社会保障", "保険"],
        "政治改革": ["政治資金", "裏金", "改革", "透明", "説明責任"]
    }

    themes = {}

    for s in member_speeches:

        text = s["speech"]

        for theme, keywords in theme_keywords.items():

            for word in keywords:

                if word in text:

                    themes[theme] = themes.get(theme, 0) + 1
                    break

    member_summary = summarize_member(
        member_speeches
    )

    votes = get_member_votes(
        speaker_name
    )

    agree_count = len(
        [v for v in votes if v["賛否"] == "賛成"]
    )

    oppose_count = len(
        [v for v in votes if v["賛否"] == "反対"]
    )

    total_votes = len(votes)

    if total_votes:
        agree_rate = round(
            agree_count / total_votes * 100,
            1
        )
    else:
        agree_rate = 0

    member_info = get_member_info(
        speaker_name
    )

    return render_template(
        "member.html",
        speaker_name=speaker_name,
        speeches=member_speeches,
        themes=themes,
        member_summary=member_summary,
        member_info=member_info,
        votes=votes,
        agree_rate=agree_rate,
        agree_count=agree_count,
        oppose_count=oppose_count
    )



@app.route("/meeting/<path:meeting_name>")
def meeting_page(meeting_name):

    default_from, default_until = get_default_dates()

    site_vote_summary = get_site_vote_summary()

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )

    meeting_speeches = []

    for i, speech in enumerate(speeches):

        if speech.get("meeting","") == meeting_name:

            speech["id"] = i

            meeting_speeches.append(
                speech
            )

    return render_template(
        "meeting.html",
        meeting_name=meeting_name,
        speeches=meeting_speeches
    )



@app.route("/votes")
def votes_page():

    votes = get_vote_summary()

    return render_template(
        "votes.html",
        votes=votes
    )



@app.route("/votes/<path:bill_name>")
def vote_detail_page(bill_name):

    detail = get_vote_detail(
        bill_name
    )

    return render_template(
        "vote_detail.html",
        detail=detail
    )



@app.route("/opinion")
def opinion_page():

    opinions = get_opinion_summary()

    return render_template(
        "opinion.html",
        opinions=opinions
    )



@app.route("/comparison")
def comparison_page():

    comparisons = get_public_comparison()

    return render_template(
        "comparison.html",
        comparisons=comparisons
    )





@app.route("/site-vote", methods=["POST"])
def site_vote():

    if "user_email" not in session:
        return redirect("/login")

    user_email = session["user_email"]
    target = request.form.get("target", "")
    vote = request.form.get("vote", "")

    with open(
        "data/site_votes.csv",
        "r",
        encoding="utf-8-sig"
    ) as f:
        rows = list(csv.reader(f))

    for row in rows[1:]:
        if len(row) >= 4 and row[0] == user_email and row[1] == target:
            return "このテーマにはすでに投票済みです。", 400

    with open(
        "data/site_votes.csv",
        "a",
        encoding="utf-8-sig",
        newline=""
    ) as f:
        writer = csv.writer(f)
        writer.writerow([
            user_email,
            target,
            vote,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

    return redirect("/")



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



@app.route("/members")
def members_page():

    default_from, default_until = get_default_dates()

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )

    ranking = create_member_ranking(
        speeches
    )

    return render_template(
        "members.html",
        ranking=ranking
    )



@app.route("/unknown-parties")
def unknown_parties_page():

    default_from, default_until = get_default_dates()

    speeches = fetch_speeches(
        from_date=default_from,
        until_date=default_until
    )

    unknown_members = get_unknown_members(
        speeches
    )

    return render_template(
        "unknown_parties.html",
        unknown_members=unknown_members
    )



@app.route("/party/<party_name>")
def party_page(party_name):

    import pandas as pd

    try:
        members = pd.read_csv(
            "data/members_all.csv",
            encoding="utf-8-sig"
        )
    except:
        members = pd.DataFrame()

    party_members = members[
        members["政党"] == party_name
    ]

    return render_template(
        "party.html",
        party_name=party_name,
        party_members=party_members.to_dict("records")
    )


if __name__ == "__main__":
    app.run(debug=True)


















