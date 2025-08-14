import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import MinMaxScaler
from datetime import datetime, date, timedelta
from typing import List, Tuple
from decimal import Decimal

class CropPricePredictor:
    def __init__(self):
        self.model = LinearRegression()
        self.scaler = MinMaxScaler()
        
    def prepare_features(self, price_history: List, transactions: List) -> pd.DataFrame:
        """Convert price history and transactions to features"""
        
        if not price_history:
            # Return dummy data if no history
            return pd.DataFrame({
                'day_of_year': [datetime.now().timetuple().tm_yday],
                'month': [datetime.now().month],
                'price_trend': [0],
                'volume_trend': [0],
                'supply_demand_ratio': [1]
            })
        
        # Create DataFrame from price history
        df = pd.DataFrame([{
            'date': p.date,
            'price': float(p.price)
        } for p in price_history])
        
        if len(df) < 2:
            return pd.DataFrame({
                'day_of_year': [datetime.now().timetuple().tm_yday],
                'month': [datetime.now().month],
                'price_trend': [0],
                'volume_trend': [0],
                'supply_demand_ratio': [1]
            })
        
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date')
        
        # Add time-based features
        df['day_of_year'] = df['date'].dt.dayofyear
        df['month'] = df['date'].dt.month
        
        # Calculate trends
        df['price_trend'] = df['price'].pct_change().fillna(0)
        
        # Calculate supply-demand from transactions
        buy_volume = sum([float(t.quantity) for t in transactions if t.transaction_type == 'BUY'])
        sell_volume = sum([float(t.quantity) for t in transactions if t.transaction_type == 'SELL'])
        
        supply_demand_ratio = (buy_volume / max(sell_volume, 1)) if sell_volume > 0 else 1
        
        df['volume_trend'] = buy_volume - sell_volume
        df['supply_demand_ratio'] = supply_demand_ratio
        
        return df[['day_of_year', 'month', 'price_trend', 'volume_trend', 'supply_demand_ratio']].fillna(0)
    
    def predict_prices(self, price_history: List, transactions: List, days_ahead: int = 7) -> Tuple[List[Decimal], List[date], float]:
        """Predict crop prices for next few days"""
        
        if not price_history:
            # Return current price if no history
            current_price = Decimal('100.00')  # Default price
            predicted_prices = [current_price] * days_ahead
            prediction_dates = [date.today() + timedelta(days=i+1) for i in range(days_ahead)]
            return predicted_prices, prediction_dates, 0.5
        
        # Get current price
        current_price = price_history[-1].price
        
        try:
            # Prepare training data
            features_df = self.prepare_features(price_history, transactions)
            
            if len(features_df) < 2:
                # Not enough data, return flat prediction
                predicted_prices = [Decimal(str(current_price))] * days_ahead
                prediction_dates = [date.today() + timedelta(days=i+1) for i in range(days_ahead)]
                return predicted_prices, prediction_dates, 0.3
            
            # Create target variable (next day price)
            prices = [float(p.price) for p in price_history]
            
            if len(prices) < 2:
                predicted_prices = [Decimal(str(current_price))] * days_ahead
                prediction_dates = [date.today() + timedelta(days=i+1) for i in range(days_ahead)]
                return predicted_prices, prediction_dates, 0.3
            
            X = features_df[:-1].values  # All but last
            y = prices[1:]  # All but first (shifted)
            
            # Train model
            if len(X) > 0 and len(y) > 0:
                self.model.fit(X, y)
                
                # Predict future prices
                predicted_prices = []
                prediction_dates = []
                
                last_features = features_df.iloc[-1:].values
                
                for i in range(days_ahead):
                    future_date = date.today() + timedelta(days=i+1)
                    prediction_dates.append(future_date)
                    
                    # Modify features for future date
                    future_features = last_features.copy()
                    future_features[0][0] = future_date.timetuple().tm_yday  # day_of_year
                    future_features[0][1] = future_date.month  # month
                    
                    predicted_price = self.model.predict(future_features)[0]
                    predicted_price = max(predicted_price, float(current_price) * 0.5)  # Minimum 50% of current
                    predicted_price = min(predicted_price, float(current_price) * 2.0)  # Maximum 200% of current
                    
                    predicted_prices.append(Decimal(str(round(predicted_price, 2))))
                
                # Calculate confidence score based on model score
                confidence = min(max(self.model.score(X, y), 0.1), 0.9)
                
                return predicted_prices, prediction_dates, confidence
            
        except Exception as e:
            print(f"Prediction error: {e}")
        
        # Fallback: return slight variations of current price
        predicted_prices = []
        prediction_dates = []
        base_price = float(current_price)
        
        for i in range(days_ahead):
            # Add small random variation
            variation = np.random.normal(0, 0.02)  # 2% standard deviation
            new_price = base_price * (1 + variation)
            predicted_prices.append(Decimal(str(round(new_price, 2))))
            prediction_dates.append(date.today() + timedelta(days=i+1))
        
        return predicted_prices, prediction_dates, 0.4

# Global predictor instance
predictor = CropPricePredictor()