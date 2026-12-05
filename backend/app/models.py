from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON, BigInteger, SmallInteger
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "user"
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    create_time = Column(DateTime, server_default=func.now())

class Conversation(Base):
    __tablename__ = "conversation"
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("user.id", ondelete="CASCADE"))
    title = Column(String(100), default="新会话")
    create_time = Column(DateTime, server_default=func.now())
    update_time = Column(DateTime, server_default=func.now(), onupdate=func.now())

class Document(Base):
    __tablename__ = "document"
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("user.id", ondelete="CASCADE"))
    file_name = Column(String(255), nullable=False)
    file_type = Column(String(50), nullable=False)
    file_path = Column(String(500), nullable=False)
    status = Column(SmallInteger, default=0) # 0:待处理, 1:处理中, 2:已完成, 3:失败
    create_time = Column(DateTime, server_default=func.now())

class Message(Base):
    __tablename__ = "message"
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    conversation_id = Column(BigInteger, ForeignKey("conversation.id", ondelete="CASCADE"))
    role = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    source_refs = Column(JSON, nullable=True)
    create_time = Column(DateTime, server_default=func.now())