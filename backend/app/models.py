from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float
from .database import Base


class CheckHistory(Base):
    __tablename__ = "check_history"

    id = Column(Integer, primary_key=True, index=True)
    password_hash = Column(String, index=True)
    length = Column(Integer)
    score = Column(Integer)
    entropy = Column(Float)
    strength_label = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
