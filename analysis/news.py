from collections import Counter

def create_news(speeches):

    keywords = {
        "物価高": ["物価", "賃金", "賃上げ", "消費"],
        "政治資金": ["政治資金", "裏金", "献金"],
        "防衛": ["防衛", "自衛隊", "安全保障"],
        "少子化": ["少子化", "子育て", "保育"],
        "税制": ["税", "減税", "増税"]
    }

    counter = Counter()

    for speech in speeches:

        text = speech.get("speech", "")

        for topic, words in keywords.items():

            for word in words:

                if word in text:
                    counter[topic] += 1
                    break

    results = []

    for topic, count in counter.most_common(5):

        results.append(
            f"{topic}について議論（{count}件）"
        )

    return results
