from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

# 这里就是定义 router 的地方，千万不能漏
router = APIRouter(prefix="/conversation", tags=["会话管理"])

@router.post("/", response_model=schemas.ConversationResponse)
def create_conversation(conv: schemas.ConversationCreate, db: Session = Depends(get_db)):
    # 因为没有用户系统，我们强行写入一个默认用户ID（比如1）
    new_conv = models.Conversation(title=conv.title, user_id=1)
    db.add(new_conv)
    db.commit()
    db.refresh(new_conv)
    return new_conv

@router.get("/")
def get_conversations(db: Session = Depends(get_db)):
    return db.query(models.Conversation).all()