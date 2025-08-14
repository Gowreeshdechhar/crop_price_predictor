from pydantic import BaseModel, validator
from decimal import Decimal
from datetime import datetime, date
from typing import Optional, List

class CropCategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class CropCategory(CropCategoryBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class CropBase(BaseModel):
    name: str
    category_id: int
    unit: str = "kg"
    current_price: Decimal = 0
    image_url: Optional[str] = None

class Crop(CropBase):
    id: int
    created_at: datetime
    category: Optional[CropCategory] = None
    
    class Config:
        from_attributes = True

class CropWithHistory(Crop):
    price_history: List['PriceHistory'] = []

class PriceHistoryBase(BaseModel):
    crop_id: int
    price: Decimal
    date: date
    market_location: Optional[str] = None

class PriceHistory(PriceHistoryBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class TransactionBase(BaseModel):
    crop_id: int
    transaction_type: str
    quantity: Decimal
    price_per_unit: Decimal
    buyer_name: Optional[str] = None
    seller_name: Optional[str] = None
    
    @validator('transaction_type')
    def validate_transaction_type(cls, v):
        if v not in ['BUY', 'SELL']:
            raise ValueError('Transaction type must be BUY or SELL')
        return v

class Transaction(TransactionBase):
    id: int
    total_amount: Decimal
    transaction_date: datetime
    crop: Optional[Crop] = None
    
    class Config:
        from_attributes = True

class PricePrediction(BaseModel):
    crop_id: int
    current_price: Decimal
    predicted_prices: List[Decimal]
    prediction_dates: List[date]
    confidence_score: float