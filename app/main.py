from fastapi import FastAPI
from app.db.session import engine
from app.db.base import Base
from app.models.chat import Chat
from app.models.message import Message
from app.api.chats import router as chats_router


app = FastAPI()
app.include_router(chats_router)
