from app.db.session import engine
from app.db.base import Base
from app.models.chat import Chat
from app.models.message import Message

Base.metadata.create_all(bind=engine)
