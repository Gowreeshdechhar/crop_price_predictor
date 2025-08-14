from sqlalchemy.orm import Session
from sqlalchemy import desc, func
from . import models, schemas
from datetime import datetime, date, timedelta
from decimal import Decimal

def get_crop_categories(db: Session):
    return db.query(models.CropCategory).all()

def get_crops_by_category(db: Session, category_id: int):
    return db.query(models.Crop).filter(models.Crop.category_id == category_id).all()

def get_crop_by_id(db: Session, crop_id: int):
    return db.query(models.Crop).filter(models.Crop.id == crop_id).first()

def get_crop_price_history(db: Session, crop_id: int, days: int = 30):
    start_date = date.today() - timedelta(days=days)
    return db.query(models.PriceHistory).filter(
        models.PriceHistory.crop_id == crop_id,
        models.PriceHistory.date >= start_date
    ).order_by(models.PriceHistory.date).all()

def create_transaction(db: Session, transaction: schemas.TransactionBase):
    total_amount = transaction.quantity * transaction.price_per_unit
    
    db_transaction = models.Transaction(
        **transaction.dict(),
        total_amount=total_amount
    )
    
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    
    # Update current price of the crop
    crop = get_crop_by_id(db, transaction.crop_id)
    if crop:
        crop.current_price = transaction.price_per_unit
        
        # Add to price history
        price_history = models.PriceHistory(
            crop_id=transaction.crop_id,
            price=transaction.price_per_unit,
            date=date.today(),
            market_location="Online Platform"
        )
        db.add(price_history)
        db.commit()
    
    return db_transaction

def get_recent_transactions(db: Session, limit: int = 10):
    return db.query(models.Transaction).order_by(
        desc(models.Transaction.transaction_date)
    ).limit(limit).all()

def get_market_summary(db: Session):
    # Get top performing crops
    recent_transactions = db.query(models.Transaction).filter(
        models.Transaction.transaction_date >= datetime.now() - timedelta(days=7)
    ).all()
    
    return {
        "total_transactions": len(recent_transactions),
        "total_volume": sum([float(t.total_amount) for t in recent_transactions]),
        "active_crops": len(set([t.crop_id for t in recent_transactions]))
    }