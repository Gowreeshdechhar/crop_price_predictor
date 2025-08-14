from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import crops, transactions
from .database import engine
from . import models

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Crop Price Predictor", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(crops.router)
app.include_router(transactions.router)

@app.get("/")
def root():
    return {"message": "Crop Price Predictor API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Add these new routes
@app.get("/categories")
def get_categories():
    """Get all crop categories"""
    return [
        {"id": 1, "name": "Cereals", "description": "Grain crops like rice, wheat, corn"},
        {"id": 2, "name": "Vegetables", "description": "Fresh vegetables and produce"},
        {"id": 3, "name": "Fruits", "description": "Fresh fruits and seasonal produce"},
        {"id": 4, "name": "Pulses", "description": "Lentils, beans and legumes"},
        {"id": 5, "name": "Spices", "description": "Herbs and spices"}
    ]

@app.get("/market/summary")
def get_market_summary():
    """Get market summary statistics"""
    return {
        "total_transactions": 1250,
        "total_volume": 125000.50,
        "active_crops": 15,
        "daily_volume": 8500.25,
        "active_traders": 342,
        "avg_price_change": 2.5,
        "top_crop": "Rice",
        "market_trend": "bullish"
    }