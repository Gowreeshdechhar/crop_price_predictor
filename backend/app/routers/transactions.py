from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from .. import crud, schemas
from ..database import get_db

router = APIRouter(prefix="/transactions", tags=["transactions"])

@router.post("/", response_model=schemas.Transaction)
def create_transaction(transaction: schemas.TransactionBase, db: Session = Depends(get_db)):
    return crud.create_transaction(db, transaction)

@router.get("/recent", response_model=List[schemas.Transaction])
def get_recent_transactions(limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_recent_transactions(db, limit)

@router.get("/summary")
def get_market_summary(db: Session = Depends(get_db)):
    return crud.get_market_summary(db)