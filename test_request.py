import requests

url = "http://127.0.0.1:5000/score"

data = {
    "type": "task2",  # 🔥 改这里测试 task1 / task2
    "question": "Some people think university education is important. Do you agree or disagree?",
    "essay": "I think university education is very important because it helps people get knowledge and jobs. However, some people think experience is more important."
}

response = requests.post(url, json=data)

print("状态码:", response.status_code)
print("返回内容:", response.json())

