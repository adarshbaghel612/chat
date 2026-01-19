from sqlalchemy import Column, Integer, String,Text,DateTime,ForeignKey
from datetime import datetime
from Backend.database import Base

class Users(Base):
    __tablename__="Users"

    id = Column(Integer, primary_key=True, index=True)
    username=Column(String(50), unique=True, index=True)
    hashed_Password=Column(String(255))


class Chat_History(Base):
    __tablename__="Chat_History"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("Users.id"), index=True)
    User= Column(Text)
    Bot=Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)