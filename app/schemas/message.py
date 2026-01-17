from pydantic import BaseModel, Field
from datetime import datetime

class MessageCreate(BaseModel):
    text: str = Field(min_length=1, max_length=5000)

class MessageResponse(BaseModel):
    id: int
    chat_id: int
    text: str
    created_at: datetime

    model_config = {"from_attributes": True}
