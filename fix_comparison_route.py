from pathlib import Path

path = Path("app.py")
text = path.read_text(encoding="utf-8")

route = '''

@app.route("/comparison")
def comparison_page():

    comparisons = get_public_comparison()

    return render_template(
        "comparison.html",
        comparisons=comparisons
    )

'''

if '@app.route("/comparison")' not in text:
    text = text.replace(
        '\nif __name__ == "__main__":',
        route + '\nif __name__ == "__main__":'
    )

path.write_text(text, encoding="utf-8")
