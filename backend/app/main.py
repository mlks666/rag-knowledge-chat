from fastapi import FastAPI
from .routers import conversation

app = FastAPI(title="RAG Knowledge Chat API", description="基于 FastAPI 的 RAG 问答系统接口")

# 注册路由
app.include_router(conversation.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to RAG Knowledge Chat API!"}