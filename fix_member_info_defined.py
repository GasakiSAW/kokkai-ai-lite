from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

old = '''    return render_template(
        "member.html",'''

new = '''    member_info = get_member_info(
        speaker_name
    )

    return render_template(
        "member.html",'''

# member_page内の最初の return render_template 直前に追加
if "member_info = get_member_info(" not in text:
    text = text.replace(old, new, 1)

path.write_text(text, encoding="utf-8")
