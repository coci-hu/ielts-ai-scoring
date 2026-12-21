# IELTS AI Scoring System

基于大语言模型的雅思作文评分 Demo：提交 Task 1 / Task 2 作文，返回按评分维度组织的评分与反馈。

## 功能

- 模拟 IELTS 写作评分（Task 1 / Task 2），输出结构化 JSON
- 单次请求内完成评分、分析、修改建议与高分范文
- 支持中英文双语反馈
- 网页表单提交，结果直接渲染

## 技术栈

- Python + Flask 3.1.3
- requests 2.33.0 直连 Moonshot API
- python-dotenv 1.2.2 读取 `.env`
- Prompt Engineering + JSON 结构化输出

## 目录结构

```text
ielts-ai-scoring/
├── app.py               # Flask 入口
├── templates/
│   └── index.html       # 前端页面
├── requirements.txt
├── test_request.py      # 接口测试脚本，固定请求 127.0.0.1:5000/score
├── .env                 # API_KEY（不要提交）
└── .gitignore
```

## 运行

```bash
pip install -r requirements.txt
```

在仓库根目录创建 `.env`：

```ini
API_KEY=你的 Moonshot API Key
```

```bash
python app.py
```

访问 `http://127.0.0.1:5000`。`app.run(debug=True)`，默认端口 5000。

## 接口

| 路由 | 方法 | 参数 |
|---|---|---|
| `/` | GET | 返回页面 |
| `/score` | POST | JSON：`type`（`task1` / `task2`，缺省 `task2`）、`question`、`essay` |

调用参数：模型 `moonshot-v1-8k`，`temperature 0.3`，`max_tokens 2000`，`USE_REAL_API=True`。失败时返回 `{"raw": ...}` 或 `{"error": ...}`。

## 运行截图

<img width="2158" height="1428" alt="评分界面截图" src="https://github.com/user-attachments/assets/326664f4-1cde-4faa-8859-d79cb3859b2a" />

## 说明

- 早期 README 写的前端路径 `static/index.html` 与实际不符，前端模板实际在 `templates/index.html`。
- 「多阶段生成」实际是单次请求返回一段结构化结果，不是多次模型调用。
- `requirements.txt` 当前通过 GitHub API 读取报符号链接异常，本地安装前请先确认文件内容完整。
- `.env` 含密钥，已被 `.gitignore` 排除，请勿提交。

## 许可

仓库未声明 License。
