from datetime import datetime
from pydantic import BaseModel


class PasswordRequest(BaseModel):
    password: str


class PasswordResponse(BaseModel):
    length: int
    score: int
    entropy: float
    strength_label: str
    feedback: list[str]
    suggestions: list[str]
    crack_time_display: str


class HistoryItem(BaseModel):
    id: int
    length: int
    score: int
    entropy: float
    strength_label: str
    created_at: datetime

    class Config:
        from_attributes = True
