# RAG 知识库问答 接口清单 (MVP阶段)

_(注：前期暂缓用户模块，使用单会话模式快速跑通 RAG 链路)_

| 接口路径                      | 方法     | 说明                                 |
| :---------------------------- | :------- | :----------------------------------- |
| `/user/login`                 | POST     | 简单登录（MVP可以先不做）            |
| `/conversation`               | GET/POST | 获取会话列表、新建会话               |
| `/conversation/{id}`          | DELETE   | 删除会话                             |
| `/document/upload`            | POST     | 文件上传，后端解析、切片、向量化入库 |
| `/document`                   | GET      | 查询当前用户文档列表                 |
| `/chat/stream`                | GET      | SSE 流式问答接口（核心！）           |
| `/conversation/{id}/messages` | GET      | 获取对话历史                         |
