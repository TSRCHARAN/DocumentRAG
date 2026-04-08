from sqlalchemy import Column, Integer, String
from db.database import Base

class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)
    user = Column(String)
    ai = Column(String)