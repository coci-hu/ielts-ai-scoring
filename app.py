from flask import Flask, request, jsonify, render_template
import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# 🔥 开关
USE_REAL_API = True  #False

API_KEY = os.getenv("API_KEY")


def build_prompt(task_type, question, essay):

    if task_type == "task1":
        return f"""
你是一位资深雅思考官（10年以上经验），请严格按照官方评分标准评估Task 1作文,不可过于严格。

【图表题目】
{question}

【学生作文】
{essay}

====================
评分与生成要求：
1. 按 Task Achievement / Coherence / Lexical / Grammar 评分
2. 总分 = 四项平均
3. 提供中英文评分理由
4. 必须逐句纠语法错
5. 必须生成一篇 Band 8 左右水平的范文
6. 范文必须：
   - 字数 ≥ 150词
   - 开头包含 overview（总览）
   - 数据对比清晰
   - 尽可能包含所包含的所有数据
   - 逻辑清晰
   - 绝不编造不存在的数据

⚠️ 只允许返回JSON

返回格式：
{{
  "type": "task1",
  "overall_score": 6.5,
  "task_achievement": {{
    "score": 6,
    "reason_en": "...",
    "reason_zh": "..."
  }},
  "coherence_cohesion": {{
    "score": 7,
    "reason_en": "...",
    "reason_zh": "..."
  }},
  "lexical_resource": {{
    "score": 6,
    "reason_en": "...",
    "reason_zh": "..."
  }},
  "grammar": {{
    "score": 7,
    "reason_en": "...",
    "reason_zh": "..."
  }},
  "corrections": [
    "[G] ...",
    "[L] ...",
    "[C] ..."
  ],
  "band_sample": {{
    "target_band": "7",
    "word_count_min": 150,
    "essay_en": "...",
    "essay_zh": "..."
  }}
}}
"""


    else:
        return f"""
你是一位资深雅思考官（10年以上经验），请严格按照官方评分标准评估Task 2作文。

【作文题目】
{question}

【学生作文】
{essay}

====================
评分与生成要求（必须严格遵守）：
1. 按 Task Response / Coherence / Lexical / Grammar 四项评分（整数）
2. 总分 = 四项平均（符合雅思规则）
3. 提供中英文评分理由
4. 必须逐句纠错（使用[G][L][C]标记）
5. 必须生成一篇 Band 8 水平的优化范文
6. 范文必须：
   - 字数 ≥ 250词
   - 逻辑清晰（引言+主体+结论）
   - 使用高级词汇 + 复杂句
   - 不偏离原文观点
   - 按照开头点明观点，两段论述（可以从正反两种方向下手），结尾再次点明观点
   - 四项评分平均达到8分

⚠️ 严格输出JSON格式，不要输出任何解释

返回格式：
{{
  "type": "task2",
  "overall_score": 6.5,
  "task_response": {{
    "score": 6,
    "reason_en": "...",
    "reason_zh": "..."
  }},
  "coherence_cohesion": {{
    "score": 7,
    "reason_en": "...",
    "reason_zh": "..."
  }},
  "lexical_resource": {{
    "score": 6,
    "reason_en": "...",
    "reason_zh": "..."
  }},
  "grammar": {{
    "score": 7,
    "reason_en": "...",
    "reason_zh": "..."
  }},
  "corrections": [
    "[G] ...",
    "[L] ...",
    "[C] ..."
  ],
  "band_sample": {{
    "target_band": "7-8",
    "word_count_min": 250,
    "essay_en": "...",
    "essay_zh": "..."
  }}
}}
"""


def call_llm(task_type, question, essay):

    # 🧪 MOCK
    if not USE_REAL_API:
        print("⚡ MOCK 模式")

        return {
            "type": task_type,
            "overall_score": 6.5,
            "task_response": {"score": 6, "reason": "论证一般"},
            "coherence_cohesion": {"score": 7, "reason": "结构清晰"},
            "lexical_resource": {"score": 6, "reason": "词汇普通"},
            "grammar": {"score": 7, "reason": "语法良好"},
            "corrections": ["[G] 错误示例 → 修改"],
            "band7_sample": {
                "essay_en": "Sample essay...",
                "essay_zh": "范文..."
            }
        }

    # 🚀 真实API
    url = "https://api.moonshot.cn/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = build_prompt(task_type, question, essay)

    data = {
        "model": "moonshot-v1-8k",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.3,
        "max_tokens": 2000  # 🔥 必加！！！！
    }

    response = requests.post(url, headers=headers, json=data)

    print("🔥 API返回:", response.text)

    result = response.json()

    # ❌ API报错
    if "choices" not in result:
        return {"error": result}

    content = result["choices"][0]["message"]["content"]

    # ✅ JSON解析
    try:
        return json.loads(content)
    except:
        print("⚠️ JSON解析失败")
        return {"raw": content}


# 🔥 接口
@app.route("/score", methods=["POST"])
def score():
    data = request.json

    task_type = data.get("type", "task2")  # 默认task2
    question = data.get("question")
    essay = data.get("essay")

    result = call_llm(task_type, question, essay)

    return jsonify(result)


@app.route("/")
def home():
    return render_template("index.html")



if __name__ == "__main__":
    app.run(debug=True)
