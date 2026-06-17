from pathlib import Path
import re

path = Path("app.py")
text = path.read_text(encoding="utf-8")

# index関数内の早すぎる news 作成行を削除
text = text.replace(
    '    news = create_news(speeches)\n',
    ''
)

# render_template の直前に news 作成を入れる
text = text.replace(
'''    important_meetings = create_important_meetings(
        speeches
    )

    return render_template(''',
'''    important_meetings = create_important_meetings(
        speeches
    )

    news = create_news(speeches)

    return render_template('''
)

path.write_text(text, encoding="utf-8")

print("news作成位置を修正しました")
