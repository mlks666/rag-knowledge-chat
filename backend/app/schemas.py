from pydantic import BaseModel
from datetime import datetime

class ConversationCreate(BaseModel):
    title: str = "新会话"

class ConversationResponse(BaseModel):
    id: int
    title: str
    create_time: datetime
    
    class Config:
        from_attributes = True