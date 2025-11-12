"""
Script để tạo dữ liệu mẫu cho Data Analytics Project
Generates realistic e-commerce sales data for analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
NUM_CUSTOMERS = 500
NUM_ORDERS = 5000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 10, 31)

# Product categories and details
PRODUCTS = {
    'Laptop': {'category': 'Electronics', 'price_range': (800, 2000), 'cost_pct': 0.6},
    'Smartphone': {'category': 'Electronics', 'price_range': (300, 1200), 'cost_pct': 0.55},
    'Headphones': {'category': 'Electronics', 'price_range': (50, 300), 'cost_pct': 0.5},
    'Tablet': {'category': 'Electronics', 'price_range': (200, 800), 'cost_pct': 0.6},
    'Monitor': {'category': 'Electronics', 'price_range': (150, 600), 'cost_pct': 0.65},
    'Keyboard': {'category': 'Accessories', 'price_range': (30, 150), 'cost_pct': 0.4},
    'Mouse': {'category': 'Accessories', 'price_range': (15, 80), 'cost_pct': 0.4},
    'USB Cable': {'category': 'Accessories', 'price_range': (5, 25), 'cost_pct': 0.3},
    'Webcam': {'category': 'Accessories', 'price_range': (40, 200), 'cost_pct': 0.5},
    'Desk Lamp': {'category': 'Home Office', 'price_range': (20, 100), 'cost_pct': 0.45},
    'Office Chair': {'category': 'Home Office', 'price_range': (100, 500), 'cost_pct': 0.7},
    'Desk': {'category': 'Home Office', 'price_range': (150, 800), 'cost_pct': 0.7},
}

REGIONS = ['North', 'South', 'East', 'West', 'Central']
CITIES = {
    'North': ['Hà Nội', 'Hải Phòng', 'Thái Nguyên'],
    'South': ['TP.HCM', 'Cần Thơ', 'Vũng Tàu'],
    'East': ['Đà Nẵng', 'Huế', 'Quảng Nam'],
    'West': ['An Giang', 'Kiên Giang', 'Đồng Tháp'],
    'Central': ['Nghệ An', 'Thanh Hóa', 'Hà Tĩnh']
}

CUSTOMER_SEGMENTS = ['Premium', 'Regular', 'Occasional']

def generate_customers(num_customers):
    """Generate customer data"""
    customers = []
    
    for i in range(num_customers):
        region = random.choice(REGIONS)
        city = random.choice(CITIES[region])
        segment = random.choices(
            CUSTOMER_SEGMENTS, 
            weights=[0.15, 0.50, 0.35]
        )[0]
        
        # Registration date (earlier customers are more likely to be premium)
        if segment == 'Premium':
            reg_date = START_DATE + timedelta(days=random.randint(0, 200))
        elif segment == 'Regular':
            reg_date = START_DATE + timedelta(days=random.randint(100, 500))
        else:
            reg_date = START_DATE + timedelta(days=random.randint(300, 650))
        
        customers.append({
            'customer_id': f'CUST{i+1:04d}',
            'segment': segment,
            'region': region,
            'city': city,
            'registration_date': reg_date
        })
    
    return pd.DataFrame(customers)

def generate_orders(num_orders, customers_df):
    """Generate order data with realistic patterns"""
    orders = []
    
    # Create product weights based on popularity
    product_names = list(PRODUCTS.keys())
    product_weights = [1.5 if p in ['Laptop', 'Smartphone'] else 1.0 for p in product_names]
    
    for i in range(num_orders):
        # Select customer
        customer = customers_df.sample(1).iloc[0]
        customer_id = customer['customer_id']
        segment = customer['segment']
        region = customer['region']
        reg_date = customer['registration_date']
        
        # Order date (after registration)
        days_after_reg = random.randint(1, (END_DATE - reg_date).days)
        order_date = reg_date + timedelta(days=days_after_reg)
        
        # Premium customers order more frequently
        if segment == 'Premium':
            order_date = order_date - timedelta(days=random.randint(0, 30))
        
        # Select product
        product_name = random.choices(product_names, weights=product_weights)[0]
        product_info = PRODUCTS[product_name]
        
        # Price with some variation
        base_price = random.uniform(*product_info['price_range'])
        
        # Seasonal discount (Nov-Dec)
        if order_date.month in [11, 12]:
            discount = random.uniform(0.1, 0.25)
        else:
            discount = random.uniform(0, 0.1)
        
        price = base_price * (1 - discount)
        
        # Quantity (premium customers buy more)
        if segment == 'Premium':
            quantity = random.choices([1, 2, 3, 4], weights=[0.4, 0.3, 0.2, 0.1])[0]
        elif segment == 'Regular':
            quantity = random.choices([1, 2, 3], weights=[0.6, 0.3, 0.1])[0]
        else:
            quantity = random.choices([1, 2], weights=[0.85, 0.15])[0]
        
        # Shipping cost
        shipping_cost = 0 if price * quantity > 500 else 20
        
        # Order status
        status = random.choices(
            ['Completed', 'Cancelled', 'Returned'],
            weights=[0.90, 0.06, 0.04]
        )[0]
        
        orders.append({
            'order_id': f'ORD{i+1:06d}',
            'order_date': order_date,
            'customer_id': customer_id,
            'product_name': product_name,
            'category': product_info['category'],
            'quantity': quantity,
            'unit_price': round(price, 2),
            'total_amount': round(price * quantity, 2),
            'shipping_cost': shipping_cost,
            'discount_pct': round(discount * 100, 1),
            'region': region,
            'status': status
        })
    
    return pd.DataFrame(orders)

def introduce_data_quality_issues(orders_df):
    """Introduce some data quality issues for students to clean"""
    df = orders_df.copy()
    
    # 1. Missing values (2-3%)
    missing_indices = np.random.choice(df.index, size=int(len(df) * 0.02), replace=False)
    df.loc[missing_indices, 'shipping_cost'] = np.nan
    
    missing_indices = np.random.choice(df.index, size=int(len(df) * 0.01), replace=False)
    df.loc[missing_indices, 'discount_pct'] = np.nan
    
    # 2. Duplicates (0.5%)
    dup_indices = np.random.choice(df.index, size=int(len(df) * 0.005), replace=False)
    duplicates = df.loc[dup_indices].copy()
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # 3. Inconsistent data types
    # Some dates as strings
    sample_indices = np.random.choice(df.index, size=int(len(df) * 0.03), replace=False)
    df.loc[sample_indices, 'order_date'] = df.loc[sample_indices, 'order_date'].astype(str)
    
    # 4. Outliers (extreme prices - data entry errors)
    outlier_indices = np.random.choice(df.index, size=5, replace=False)
    df.loc[outlier_indices, 'unit_price'] = df.loc[outlier_indices, 'unit_price'] * 10
    
    return df

def main():
    """Generate all datasets"""
    print("🚀 Generating Data Analytics Sample Data...")
    
    # Generate customers
    print("\n📊 Generating customer data...")
    customers_df = generate_customers(NUM_CUSTOMERS)
    print(f"✅ Created {len(customers_df)} customers")
    
    # Generate orders
    print("\n📦 Generating order data...")
    orders_df = generate_orders(NUM_ORDERS, customers_df)
    print(f"✅ Created {len(orders_df)} orders")
    
    # Introduce data quality issues
    print("\n🔧 Introducing data quality issues for learning...")
    orders_with_issues = introduce_data_quality_issues(orders_df)
    print(f"✅ Added realistic data quality issues")
    
    # Create products reference table
    print("\n📋 Creating product reference data...")
    products_data = []
    for product_name, info in PRODUCTS.items():
        products_data.append({
            'product_name': product_name,
            'category': info['category'],
            'avg_cost_pct': info['cost_pct']
        })
    products_df = pd.DataFrame(products_data)
    
    # Save to CSV
    print("\n💾 Saving data to CSV files...")
    customers_df.to_csv('customers.csv', index=False)
    orders_with_issues.to_csv('orders.csv', index=False)
    products_df.to_csv('products.csv', index=False)
    
    # Also save clean version for comparison
    orders_df.to_csv('orders_clean.csv', index=False)
    
    print("\n✅ Data generation complete!")
    print("\nFiles created:")
    print("  - customers.csv (Customer master data)")
    print("  - orders.csv (Order transactions with data quality issues)")
    print("  - orders_clean.csv (Clean version for reference)")
    print("  - products.csv (Product reference data)")
    
    # Print summary statistics
    print("\n📈 Data Summary:")
    print(f"  - Date Range: {orders_df['order_date'].min()} to {orders_df['order_date'].max()}")
    print(f"  - Total Revenue: ${orders_df[orders_df['status']=='Completed']['total_amount'].sum():,.2f}")
    print(f"  - Average Order Value: ${orders_df[orders_df['status']=='Completed']['total_amount'].mean():.2f}")
    print(f"  - Completion Rate: {(orders_df['status']=='Completed').sum()/len(orders_df)*100:.1f}%")

if __name__ == "__main__":
    main()

