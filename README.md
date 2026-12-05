# 📚 RAG Knowledge Chat (智能知识库问答系统)

一个基于 React + FastAPI + LangChain 构建的全栈 RAG（检索增强生成）应用。支持私有文档上传、向量化检索，并实现类 ChatGPT 的流式打字机问答体验。

## ✨ 核心功能
- **📄 文档管理**：支持 TXT/PDF/DOCX 格式上传，后端自动解析并按 512 字符/80 重叠度切片。
- **🧠 RAG 核心链路**：基于 FAISS 向量库进行相似度检索，结合专属 Prompt 模版，有效防止大模型幻觉。
- **⚡ 流式对话体验**：后端使用 SSE (Server-Sent Events) 推送，前端利用 EventSource 逐字渲染，实现丝滑的打字机效果。
- **🔗 引用溯源**：回答下方自动附带检索到的原文切片来源，提升可信度。

## 🛠️ 技术栈
- **前端**：React 18, TypeScript, Vite, React Router
- **后端**：Python 3.11, FastAPI, Uvicorn, SQLAlchemy
- **AI 框架**：LangChain, FAISS, OpenAI SDK (接入 SiliconFlow 免费模型)
- **数据库**：MySQL 8.0 (业务数据), FAISS (向量数据)

## 🚀 本地运行指南
1. 克隆仓库 ...
2. 后端配置：进入 `backend`，安装依赖，配置 `.env` 文件，启动 MySQL，运行 `uvicorn app.main:app --reload`。
3. 前端配置：进入 `frontend`，运行 `npm install`，然后 `npm run dev`。

## 📸 项目截图
<img width="1626" height="1196" alt="image" src="https://github.com/user-attachments/assets/4edc8243-a35a-42a1-aecb-9b90643831bc" />
