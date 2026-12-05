from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 使用 pymysql 连接 Docker 里的 MySQL
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/rag_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 获取数据库会话的依赖项
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()