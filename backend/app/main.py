import hashlib
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import models, schemas
from .checker import analyze
from .database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Password Checker API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"service": "password-checker", "status": "ok"}


@app.post("/api/check", response_model=schemas.PasswordResponse)
def check_password(payload: schemas.PasswordRequest, db: Session = Depends(get_db)):
    result = analyze(payload.password)

    if payload.password:
        digest = hashlib.sha256(payload.password.encode()).hexdigest()
        entry = models.CheckHistory(
            password_hash=digest,
            length=result["length"],
            score=result["score"],
            entropy=result["entropy"],
            strength_label=result["strength_label"],
        )
        db.add(entry)
        db.commit()

    return result


@app.get("/api/history", response_model=list[schemas.HistoryItem])
def get_history(limit: int = 20, db: Session = Depends(get_db)):
    return (
        db.query(models.CheckHistory)
        .order_by(models.CheckHistory.created_at.desc())
        .limit(limit)
        .all()
    )
