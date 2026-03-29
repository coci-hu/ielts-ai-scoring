# 🎯 IELTS AI Scoring System

基于大语言模型（LLM）的雅思作文智能评分系统，模拟官方评分标准，对用户作文进行自动评分与结构化反馈。

---

## 🚀 项目亮点

- 📊 模拟 IELTS 官方评分（Task1 / Task2）
- 🧠 基于 Prompt Engineering 实现结构化输出
- 🧩 多阶段生成：评分 → 分析 → 修改 → 高分范文
- 📄 支持中英文双语反馈
- 🌐 提供 Web Demo（输入作文 → 输出评分）

---

## 🛠 技术栈

- Python
- Flask
- LLM API（Moonshot / 可扩展 OpenAI / DeepSeek）
- Prompt Engineering
- JSON 结构化输出

---

## ⚙️ 项目结构

    ielts-ai-scoring/
    │
    ├── app.py # 后端主程序
    ├── test_request.py # 接口测试
    ├── requirements.txt
    ├── .env # API_KEY（不上传）
    ├── static/
    │ └── index.html # 前端页面

---

## 🧪 使用方法

### 1️⃣ 安装依赖

```bash
pip install -r requirements.txt
```

### 2️⃣ 配置 API KEY

API_KEY=你的key

### 3️⃣ 启动服务

python app.py

### 运行Demo截图

<img width="2158" height="1428" alt="image" src="https://github.com/user-attachments/assets/326664f4-1cde-4faa-8859-d79cb3859b2a" />



### ⚠️ 注意：请勿将 `.env` 文件上传到 GitHub，以防止 API Key 泄露。

