from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta
import random
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/crops", tags=["crops"])

# Mock data for testing - replace with actual database queries
MOCK_CROPS = [
    {
        "id": 1,
        "name": "Rice",
        "current_price": 45.50,
        "unit": "kg",
        "category_id": 1,
        "description": "Premium Basmati Rice"
    },
    {
        "id": 2,
        "name": "Wheat",
        "current_price": 32.75,
        "unit": "kg",
        "category_id": 1,
        "description": "High Quality Wheat"
    },
    {
        "id": 3,
        "name": "Corn",
        "current_price": 28.90,
        "unit": "kg",
        "category_id": 1,
        "description": "Sweet Corn"
    },
    {
        "id": 4,
        "name": "Tomato",
        "current_price": 25.00,
        "unit": "kg",
        "category_id": 2,
        "description": "Fresh Tomatoes"
    },
    {
        "id": 5,
        "name": "Onion",
        "current_price": 35.20,
        "unit": "kg",
        "category_id": 2,
        "description": "Red Onions"
    },
    {
        "id": 6,
        "name": "Potato",
        "current_price": 20.15,
        "unit": "kg",
        "category_id": 2,
        "description": "Fresh Potatoes"
    }
]

@router.get("/")
def get_all_crops():
    """Get all available crops"""
    return MOCK_CROPS

@router.get("/{crop_id}")
def get_crop_by_id(crop_id: int):
    """Get specific crop by ID"""
    crop = next((crop for crop in MOCK_CROPS if crop["id"] == crop_id), None)
    if not crop:
        raise HTTPException(status_code=404, detail="Crop not found")
    return crop

@router.get("/{crop_id}/history")
def get_crop_price_history(crop_id: int, days: int = 30):
    """Get price history for a specific crop"""
    crop = next((crop for crop in MOCK_CROPS if crop["id"] == crop_id), None)
    if not crop:
        raise HTTPException(status_code=404, detail="Crop not found")
    
    # Generate mock price history
    history = []
    base_price = crop["current_price"]
    
    for i in range(days):
        date = datetime.now() - timedelta(days=days-i)
        # Generate realistic price variation
        variation = random.uniform(-0.1, 0.1)  # ±10% variation
        price = base_price * (1 + variation)
        
        history.append({
            "date": date.isoformat(),
            "price": round(price, 2),
            "volume": random.randint(100, 1000)
        })
    
    return history

@router.get("/{crop_id}/predict")
def predict_crop_price(crop_id: int, days: int = 7):
    """Get price predictions for a specific crop"""
    crop = next((crop for crop in MOCK_CROPS if crop["id"] == crop_id), None)
    if not crop:
        raise HTTPException(status_code=404, detail="Crop not found")
    
    # Generate mock predictions
    predictions = []
    base_price = crop["current_price"]
    
    for i in range(1, days + 1):
        future_date = datetime.now() + timedelta(days=i)
        # Generate trending prediction (slight upward trend with some randomness)
        trend_factor = 1 + (i * 0.005)  # 0.5% increase per day
        random_factor = random.uniform(0.95, 1.05)  # ±5% randomness
        predicted_price = base_price * trend_factor * random_factor
        
        predictions.append({
            "date": future_date.isoformat(),
            "price": round(predicted_price, 2),
            "confidence": round(random.uniform(0.7, 0.95), 2)
        })
    
    return {
        "crop_id": crop_id,
        "crop_name": crop["name"],
        "predictions": predictions,
        "confidence_score": round(random.uniform(0.75, 0.90), 2),
        "model_version": "v1.0.0"
    }