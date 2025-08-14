import psycopg2
from datetime import date, timedelta
import random

# CHANGE THIS PASSWORD TO MATCH YOUR POSTGRESQL PASSWORD
conn = psycopg2.connect(
    host="localhost",
    database="crop_price_db",
    user="postgres",
    password="your_password"  # Replace with your actual password
)

cur = conn.cursor()

# Sample crops data
crops_data = [
    # Grains (category_id = 1)
    (1, "Rice", 1, "kg", 45.50),
    (2, "Wheat", 1, "kg", 32.25),
    (3, "Corn", 1, "kg", 28.75),
    
    # Vegetables (category_id = 2)
    (4, "Tomato", 2, "kg", 25.00),
    (5, "Onion", 2, "kg", 18.50),
    (6, "Potato", 2, "kg", 22.00),
    (7, "Carrot", 2, "kg", 35.00),
    
    # Fruits (category_id = 3)
    (8, "Apple", 3, "kg", 120.00),
    (9, "Banana", 3, "dozen", 40.00),
    (10, "Orange", 3, "kg", 60.00),
    
    # Flowers (category_id = 4)
    (11, "Rose", 4, "dozen", 150.00),
    (12, "Jasmine", 4, "kg", 200.00),
    (13, "Marigold", 4, "kg", 80.00),
    
    # Dry Fruits (category_id = 5)
    (14, "Almonds", 5, "kg", 800.00),
    (15, "Cashews", 5, "kg", 750.00),
    (16, "Dates", 5, "kg", 400.00),
    
    # Spices (category_id = 6)
    (17, "Turmeric", 6, "kg", 180.00),
    (18, "Red Chili", 6, "kg", 220.00),
    (19, "Coriander", 6, "kg", 160.00)
]

# Insert crops
for crop in crops_data:
    cur.execute("""
        INSERT INTO crops (id, name, category_id, unit, current_price) 
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (id) DO NOTHING
    """, crop)

# Generate sample price history for past 30 days
for crop_id in range(1, 20):
    base_price = crops_data[crop_id-1][4]  # Get base price
    
    for days_back in range(30, 0, -1):
        price_date = date.today() - timedelta(days=days_back)
        # Add some realistic price variation
        variation = random.uniform(-0.15, 0.15)  # ±15%
        price = base_price * (1 + variation)
        
        cur.execute("""
            INSERT INTO price_history (crop_id, price, date, market_location)
            VALUES (%s, %s, %s, %s)
        """, (crop_id, round(price, 2), price_date, "Sample Market"))

# Generate sample transactions
transaction_types = ["BUY", "SELL"]
buyer_names = ["Rahul Sharma", "Priya Patel", "Amit Kumar", "Sunita Devi", "Raj Singh"]
seller_names = ["Krishna Farm", "Green Valley", "Organic Produce", "Local Farmer", "Fresh Harvest"]

for _ in range(50):
    crop_id = random.randint(1, 19)
    t_type = random.choice(transaction_types)
    quantity = round(random.uniform(10, 500), 2)
    base_price = crops_data[crop_id-1][4]
    price_variation = random.uniform(-0.1, 0.1)
    price_per_unit = round(base_price * (1 + price_variation), 2)
    
    buyer = random.choice(buyer_names) if t_type == "BUY" else None
    seller = random.choice(seller_names) if t_type == "SELL" else None
    
    cur.execute("""
        INSERT INTO transactions (crop_id, transaction_type, quantity, price_per_unit, total_amount, buyer_name, seller_name)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (crop_id, t_type, quantity, price_per_unit, quantity * price_per_unit, buyer, seller))

conn.commit()
cur.close()
conn.close()

print("Sample data inserted successfully!")