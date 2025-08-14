from sqlalchemy import Column, Integer, String, Text, DECIMAL, DateTime, Date, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class CropCategory(Base):
    __tablename__ = "crop_categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    
    crops = relationship("Crop", back_populates="category")

class Crop(Base):
    __tablename__ = "crops"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category_id = Column(Integer, ForeignKey("crop_categories.id"))
    unit = Column(String(20), default="kg")
    current_price = Column(DECIMAL(10, 2), default=0)
    image_url = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    
    category = relationship("CropCategory", back_populates="crops")
    price_history = relationship("PriceHistory", back_populates="crop")
    transactions = relationship("Transaction", back_populates="crop")

class PriceHistory(Base):
    __tablename__ = "price_history"
    
    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"))
    price = Column(DECIMAL(10, 2), nullable=False)
    date = Column(Date, nullable=False)
    market_location = Column(String(100))
    created_at = Column(DateTime, server_default=func.now())
    
    crop = relationship("Crop", back_populates="price_history")

class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"))
    transaction_type = Column(String(10), nullable=False)  # BUY or SELL
    quantity = Column(DECIMAL(10, 2), nullable=False)
    price_per_unit = Column(DECIMAL(10, 2), nullable=False)
    total_amount = Column(DECIMAL(12, 2), nullable=False)
    buyer_name = Column(String(100))
    seller_name = Column(String(100))
    transaction_date = Column(DateTime, server_default=func.now())
    
    crop = relationship("Crop", back_populates="transactions")