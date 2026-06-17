import os
import json
from pathlib import Path

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(
    Path(__file__).resolve().parent.parent / ".env",
    override=True
)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

CACHE_FILE = "data/ai_cache.json"


def load_cache():

    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, encoding="utf-8-sig") as f:
            return json.load(f)

    return {}


def save_cache(cache):

    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)


def analyze_speech(text):

    cache = load_cache()
    cache_key = text[:500]

    if cache_key in cache:
        return cache[cache_key]

    text = text[:3000]

    prompt = f"""
以下の国会発言を分析してください。

必ずJSONのみで返してください。

形式:
{{
  "summary": "",
  "claim": "",
  "reason": "",
  "theme": "",
  "stance": "",
  "stance_reason": "",
  "important_points": [],
  "fact_check_points": []
}}

条件:
- summary は100字以内
- stance は必ず「賛成」「反対」「中立」「不明」のどれか
- stance_reason は賛成・反対・中立と判断した理由
- fact_check_points は統計や資料で確認すべき点

発言:
{text}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        content = response.choices[0].message.content.strip()
        content = content.replace("```json", "").replace("```", "").strip()

        result = json.loads(content)

        cache[cache_key] = result
        save_cache(cache)

        return result

    except Exception as e:
        return {
            "summary": f"AI分析エラー: {e}",
            "claim": "",
            "reason": "",
            "theme": "",
            "stance": "不明",
            "stance_reason": "",
            "important_points": [],
            "fact_check_points": []
        }
