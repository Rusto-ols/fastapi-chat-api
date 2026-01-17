from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import select, desc  # ← ДОБАВЬ ЭТО
from app.db.session import get_db
from app.models.chat import Chat
from app.models.message import Message
from app.schemas.chat import ChatCreate, ChatResponse
from app.schemas.message import MessageCreate, MessageResponse

router = APIRouter(prefix="/chats", tags=["Chats"])


@router.post("/", response_model=ChatResponse)
def create_chat(payload: ChatCreate, db: Session = Depends(get_db)):
    chat = Chat(title=payload.title.strip())
    db.add(chat)
    db.commit()
    db.refresh(chat)
    return chat


@router.post("/{chat_id}/messages", response_model=MessageResponse)
def create_message(chat_id: int, payload: MessageCreate, db: Session = Depends(get_db)):
    chat = db.get(Chat, chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")

    message = Message(chat_id=chat_id, text=payload.text.strip())
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


@router.get("/{chat_id}")
def get_chat(
        chat_id: int,
        limit: int = Query(default=20, le=100),
        db: Session = Depends(get_db),
):
    chat = db.get(Chat, chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")

    messages = db.execute(
        select(Message)
        .where(Message.chat_id == chat_id)
        .order_by(desc(Message.created_at))
        .limit(limit)
    ).scalars().all()

    return {
        "chat": chat,
        "messages": messages
    }


@router.delete("/{chat_id}", status_code=204)
def delete_chat(
        chat_id: int,
        db: Session = Depends(get_db),
):
    """Удалить чат вместе со всеми сообщениями"""
    chat = db.get(Chat, chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")

    db.delete(chat)
    db.commit()
    return
