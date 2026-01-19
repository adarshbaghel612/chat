from fastapi import FastAPI,Depends,Request,HTTPException
from pydantic import BaseModel
from datetime import datetime
from Backend.model_loader import generate_response
from Backend.database import Base,engine,get_db
from sqlalchemy.orm import Session
from table import Chat_History
from Backend.auth_routes import router as auth_router
from Backend.Dependencies import get_current_user
from Backend.rate_limiting import rate_limiter

app = FastAPI()
Base.metadata.create_all(bind=engine)



app.include_router(auth_router)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str
    timestamp: str

class UserCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


@app.post("/chat", dependencies=[Depends(rate_limiter)],response_model=ChatResponse)
def chat(request: ChatRequest,db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    reply = generate_response(request.message)
    chat_record=Chat_History(
        user_id=current_user.id,
        User=request.message,
        Bot=reply
    )
    db.add(chat_record)
    db.commit()
    return ChatResponse(
        reply=reply,
        timestamp=datetime.utcnow().isoformat()
    )

@app.get("/Chathistory")
def History(db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    chats=db.query(Chat_History).filter(Chat_History.user_id==current_user.id).order_by(Chat_History.created_at.desc()).all()
    return[
        {
            "id": chat.id,
            "user_message": chat.User,
            "bot_response": chat.Bot,
            "created_at": chat.created_at
        }
        for chat in chats
    ]

@app.get("/chat/delete-all")
def Clear_Chat_History(db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    deleted=db.query(Chat_History).filter(Chat_History.user_id==current_user.id).delete()
    db.commit()
    return{
        "message": "All chat history deleted",
        "rows_deleted": deleted
    }

@app.get("/")
def health():
    return {"status": "Everything is OK!"}
