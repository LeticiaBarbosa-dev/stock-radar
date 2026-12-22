from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.stock import Stock
from app.schemas.stock import StockCreate, StockRead

router = APIRouter(prefix="/stocks", tags=["stocks"])


@router.post("", response_model=StockRead, status_code=status.HTTP_201_CREATED)
def create_stock(payload: StockCreate, db: Session = Depends(get_db)):
    stock = Stock(**payload.model_dump())
    db.add(stock)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A ação {payload.ticker} já está cadastrada.",
        )
    db.refresh(stock)
    return stock


@router.get("", response_model=list[StockRead])
def list_stocks(db: Session = Depends(get_db)):
    return db.scalars(select(Stock).order_by(Stock.ticker)).all()