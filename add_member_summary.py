from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

if "from analysis.member_summary import summarize_member" not in text:
    text = text.replace(
        "from analysis.ai import analyze_speech",
        "from analysis.ai import analyze_speech\nfrom analysis.member_summary import summarize_member"
    )

old = '''    return render_template(
        "member.html",
        speaker_name=speaker_name,
        speeches=member_speeches,
        themes=themes
    )'''

new = '''    member_summary = summarize_member(
        member_speeches
    )

    return render_template(
        "member.html",
        speaker_name=speaker_name,
        speeches=member_speeches,
        themes=themes,
        member_summary=member_summary
    )'''

text = text.replace(old, new)

path.write_text(text, encoding="utf-8")
