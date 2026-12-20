from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import get_db

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Stock Radar API está funcionando!",
        "status": "online",
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Stock Radar",
    }


@router.get("/health/db")
def health_check_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {
        "status": "healthy",
        "database": "connected",
    }