"""
Script to create the comprehensive Jupyter notebook for Data Analytics
"""

import nbformat as nbf

# Create a new notebook
nb = nbf.v4.new_notebook()

# Define all cells
cells = [
    # Header
    nbf.v4.new_markdown_cell("""# 📊 Data Analytics Project: Phân Tích Bán Hàng E-commerce

## Mục tiêu học tập
Trong project này, chúng ta sẽ học:
- ✅ Import và khám phá dữ liệu
- ✅ Làm sạch và xử lý dữ liệu
- ✅ Exploratory Data Analysis (EDA)
- ✅ Trực quan hóa dữ liệu
- ✅ Phân tích nâng cao (RFM, Cohort Analysis)
- ✅ Rút ra insights và recommendations

---"""),

    # Part 1: Setup
    nbf.v4.new_markdown_cell("## 📚 Part 1: Setup và Import Libraries"),
    
    nbf.v4.new_code_cell("""# Import các thư viện cần thiết
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings

# Statistical libraries
from scipy import stats
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Configuration
warnings.filterwarnings('ignore')
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 100)
pd.set_option('display.float_format', lambda x: '%.2f' % x)

# Matplotlib configuration
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
%matplotlib inline

print("✅ Libraries imported successfully!")"""),

    # Part 2: Data Loading
    nbf.v4.new_markdown_cell("""## 📥 Part 2: Data Loading và First Look

### 2.1 Load Data"""),
    
    nbf.v4.new_code_cell("""# Load datasets
print("📂 Loading datasets...\\n")

orders = pd.read_csv('orders.csv')
customers = pd.read_csv('customers.csv')
products = pd.read_csv('products.csv')

print(f"✅ Orders: {orders.shape[0]} rows, {orders.shape[1]} columns")
print(f"✅ Customers: {customers.shape[0]} rows, {customers.shape[1]} columns")
print(f"✅ Products: {products.shape[0]} rows, {products.shape[1]} columns")"""),

    nbf.v4.new_markdown_cell("### 2.2 Initial Data Exploration"),
    
    nbf.v4.new_code_cell("""# Xem cấu trúc dữ liệu Orders
print("📊 ORDERS DATA STRUCTURE\\n")
print(orders.info())
print("\\n" + "="*50 + "\\n")
print("Sample data:")
orders.head()"""),

    nbf.v4.new_code_cell("""# Xem cấu trúc dữ liệu Customers
print("👥 CUSTOMERS DATA STRUCTURE\\n")
print(customers.info())
print("\\n" + "="*50 + "\\n")
customers.head()"""),

    nbf.v4.new_code_cell("""# Xem cấu trúc dữ liệu Products
print("📦 PRODUCTS DATA STRUCTURE\\n")
products"""),

    # Part 3: Data Cleaning
    nbf.v4.new_markdown_cell("""## 🧹 Part 3: Data Cleaning và Preprocessing

### 3.1 Kiểm tra Data Quality Issues"""),
    
    nbf.v4.new_code_cell("""# Function để kiểm tra data quality
def check_data_quality(df, name="Dataset"):
    print(f"🔍 DATA QUALITY CHECK: {name}")
    print("="*60)
    
    # 1. Missing values
    print("\\n1️⃣ MISSING VALUES:")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df)) * 100
    missing_df = pd.DataFrame({
        'Missing Count': missing,
        'Percentage': missing_pct
    })
    print(missing_df[missing_df['Missing Count'] > 0])
    
    # 2. Duplicates
    print("\\n2️⃣ DUPLICATES:")
    duplicates = df.duplicated().sum()
    print(f"Total duplicate rows: {duplicates}")
    
    # 3. Data types
    print("\\n3️⃣ DATA TYPES:")
    print(df.dtypes)
    
    print("\\n" + "="*60 + "\\n")

# Check orders data quality
check_data_quality(orders, "Orders")"""),

    nbf.v4.new_markdown_cell("### 3.2 Xử lý Missing Values"),
    
    nbf.v4.new_code_cell("""# Tạo copy để làm việc
orders_clean = orders.copy()

print("🔧 CLEANING MISSING VALUES\\n")

# 1. Xử lý shipping_cost - fill bằng median
median_shipping = orders_clean['shipping_cost'].median()
orders_clean['shipping_cost'].fillna(median_shipping, inplace=True)
print(f"✅ Filled shipping_cost with median: {median_shipping}")

# 2. Xử lý discount_pct - fill bằng 0 (no discount)
orders_clean['discount_pct'].fillna(0, inplace=True)
print("✅ Filled discount_pct with 0")

print("\\n✅ Missing values handled!")
print(f"Remaining missing values: {orders_clean.isnull().sum().sum()}")"""),

    nbf.v4.new_markdown_cell("### 3.3 Xử lý Duplicates"),
    
    nbf.v4.new_code_cell("""# Xử lý duplicates
print(f"Before: {len(orders_clean)} rows")
orders_clean = orders_clean.drop_duplicates()
print(f"After: {len(orders_clean)} rows")
print(f"✅ Removed {len(orders) - len(orders_clean)} duplicate rows")"""),

    nbf.v4.new_markdown_cell("### 3.4 Chuyển đổi Data Types"),
    
    nbf.v4.new_code_cell("""# Convert date columns
print("📅 Converting date columns...")
orders_clean['order_date'] = pd.to_datetime(orders_clean['order_date'])
customers['registration_date'] = pd.to_datetime(customers['registration_date'])

print("\\n✅ Data types updated:")
print(orders_clean.dtypes)"""),

    nbf.v4.new_markdown_cell("### 3.5 Xử lý Outliers"),
    
    nbf.v4.new_code_cell("""# Detect outliers using IQR method
def detect_outliers_iqr(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 3 * IQR  # Using 3*IQR for extreme outliers
    upper_bound = Q3 + 3 * IQR
    return lower_bound, upper_bound

# Check for outliers in unit_price
lower, upper = detect_outliers_iqr(orders_clean, 'unit_price')
outliers = orders_clean[(orders_clean['unit_price'] < lower) | (orders_clean['unit_price'] > upper)]

print(f"🔍 Detected {len(outliers)} outliers in unit_price")
print(f"Lower bound: ${lower:.2f}, Upper bound: ${upper:.2f}")
print("\\nOutliers:")
print(outliers[['order_id', 'product_name', 'unit_price', 'quantity', 'total_amount']])

# Remove extreme outliers (likely data entry errors)
print("\\n🔧 Removing extreme outliers...")
orders_clean = orders_clean[(orders_clean['unit_price'] >= lower) & (orders_clean['unit_price'] <= upper)]
print(f"✅ Removed {len(outliers)} outlier records")"""),

    nbf.v4.new_markdown_cell("### 3.6 Feature Engineering"),
    
    nbf.v4.new_code_cell("""# Create additional features
print("⚙️ FEATURE ENGINEERING\\n")

# 1. Temporal features
orders_clean['year'] = orders_clean['order_date'].dt.year
orders_clean['month'] = orders_clean['order_date'].dt.month
orders_clean['quarter'] = orders_clean['order_date'].dt.quarter
orders_clean['day_of_week'] = orders_clean['order_date'].dt.dayofweek
orders_clean['day_name'] = orders_clean['order_date'].dt.day_name()
orders_clean['month_name'] = orders_clean['order_date'].dt.month_name()
print("✅ Created temporal features")

# 2. Revenue features
orders_clean['revenue'] = orders_clean.apply(
    lambda x: x['total_amount'] if x['status'] == 'Completed' else 0, axis=1
)
print("✅ Created revenue feature")

# 3. Discount amount
orders_clean['discount_amount'] = orders_clean['total_amount'] * (orders_clean['discount_pct'] / 100)
print("✅ Created discount_amount feature")

# 4. Season
def get_season(month):
    if month in [12, 1, 2]:
        return 'Winter'
    elif month in [3, 4, 5]:
        return 'Spring'
    elif month in [6, 7, 8]:
        return 'Summer'
    else:
        return 'Fall'

orders_clean['season'] = orders_clean['month'].apply(get_season)
print("✅ Created season feature")

print("\\n📊 New features:")
print(orders_clean[['order_date', 'year', 'month', 'quarter', 'season', 'revenue']].head())"""),

    # Part 4: EDA
    nbf.v4.new_markdown_cell("""## 📊 Part 4: Exploratory Data Analysis (EDA)

### 4.1 Descriptive Statistics"""),
    
    nbf.v4.new_code_cell("""# Overall statistics
print("📈 OVERALL STATISTICS\\n")
print("="*60)

# Numeric columns statistics
print("\\nNumeric Features:")
print(orders_clean[['quantity', 'unit_price', 'total_amount', 'shipping_cost', 'discount_pct']].describe())"""),

    nbf.v4.new_code_cell("""# Business metrics
print("💰 KEY BUSINESS METRICS\\n")
print("="*60)

total_orders = len(orders_clean)
completed_orders = len(orders_clean[orders_clean['status'] == 'Completed'])
total_revenue = orders_clean['revenue'].sum()
avg_order_value = orders_clean[orders_clean['status'] == 'Completed']['total_amount'].mean()
total_customers = orders_clean['customer_id'].nunique()

print(f"📦 Total Orders: {total_orders:,}")
print(f"✅ Completed Orders: {completed_orders:,} ({completed_orders/total_orders*100:.1f}%)")
print(f"💵 Total Revenue: ${total_revenue:,.2f}")
print(f"📊 Average Order Value: ${avg_order_value:.2f}")
print(f"👥 Total Customers: {total_customers:,}")
print(f"🔁 Orders per Customer: {total_orders/total_customers:.2f}")"""),

    nbf.v4.new_markdown_cell("### 4.2 Order Status Analysis"),
    
    nbf.v4.new_code_cell("""# Visualize order status
fig, axes = plt.subplots(1, 2, figsize=(15, 5))

# Count plot
status_counts = orders_clean['status'].value_counts()
axes[0].bar(status_counts.index, status_counts.values, color=['green', 'red', 'orange'])
axes[0].set_title('Order Status Distribution', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Count')
axes[0].set_xlabel('Status')
for i, v in enumerate(status_counts.values):
    axes[0].text(i, v + 50, str(v), ha='center', fontweight='bold')

# Pie chart
colors = ['#2ecc71', '#e74c3c', '#f39c12']
axes[1].pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%',
            colors=colors, startangle=90)
axes[1].set_title('Order Status Proportion', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.show()"""),

    nbf.v4.new_markdown_cell("### 4.3 Sales Trend Analysis"),
    
    nbf.v4.new_code_cell("""# Monthly revenue trend
monthly_revenue = orders_clean[orders_clean['status'] == 'Completed'].groupby(
    orders_clean['order_date'].dt.to_period('M')
)['revenue'].sum().reset_index()
monthly_revenue['order_date'] = monthly_revenue['order_date'].dt.to_timestamp()

# Plot
fig, ax = plt.subplots(figsize=(16, 6))
ax.plot(monthly_revenue['order_date'], monthly_revenue['revenue'], 
        marker='o', linewidth=2, markersize=8, color='#3498db')
ax.fill_between(monthly_revenue['order_date'], monthly_revenue['revenue'], 
                 alpha=0.3, color='#3498db')
ax.set_title('📈 Monthly Revenue Trend', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Month', fontsize=12)
ax.set_ylabel('Revenue ($)', fontsize=12)
ax.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Statistics
print("\\n📊 Monthly Revenue Statistics:")
print(f"Average Monthly Revenue: ${monthly_revenue['revenue'].mean():,.2f}")
print(f"Highest Month: ${monthly_revenue['revenue'].max():,.2f}")
print(f"Lowest Month: ${monthly_revenue['revenue'].min():,.2f}")"""),

    nbf.v4.new_markdown_cell("### 4.4 Product Analysis"),
    
    nbf.v4.new_code_cell("""# Top products by revenue
product_revenue = orders_clean[orders_clean['status'] == 'Completed'].groupby('product_name').agg({
    'revenue': 'sum',
    'quantity': 'sum',
    'order_id': 'count'
}).rename(columns={'order_id': 'num_orders'}).sort_values('revenue', ascending=False)

product_revenue['avg_order_value'] = product_revenue['revenue'] / product_revenue['num_orders']

print("🏆 TOP PRODUCTS BY REVENUE\\n")
print(product_revenue.head(10))"""),

    nbf.v4.new_code_cell("""# Visualize top 10 products
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# 1. Revenue by product
top_products = product_revenue.head(10)
axes[0, 0].barh(range(len(top_products)), top_products['revenue'], color='#3498db')
axes[0, 0].set_yticks(range(len(top_products)))
axes[0, 0].set_yticklabels(top_products.index)
axes[0, 0].set_xlabel('Revenue ($)')
axes[0, 0].set_title('💰 Top 10 Products by Revenue', fontweight='bold', fontsize=12)
axes[0, 0].invert_yaxis()

# 2. Quantity sold
top_qty = product_revenue.sort_values('quantity', ascending=False).head(10)
axes[0, 1].barh(range(len(top_qty)), top_qty['quantity'], color='#2ecc71')
axes[0, 1].set_yticks(range(len(top_qty)))
axes[0, 1].set_yticklabels(top_qty.index)
axes[0, 1].set_xlabel('Units Sold')
axes[0, 1].set_title('📦 Top 10 Products by Quantity', fontweight='bold', fontsize=12)
axes[0, 1].invert_yaxis()

# 3. Category performance
category_revenue = orders_clean[orders_clean['status'] == 'Completed'].groupby('category')['revenue'].sum().sort_values(ascending=False)
axes[1, 0].bar(range(len(category_revenue)), category_revenue.values, color='#e74c3c')
axes[1, 0].set_xticks(range(len(category_revenue)))
axes[1, 0].set_xticklabels(category_revenue.index, rotation=45)
axes[1, 0].set_ylabel('Revenue ($)')
axes[1, 0].set_title('📊 Revenue by Category', fontweight='bold', fontsize=12)

# 4. Average order value by product
top_aov = product_revenue.sort_values('avg_order_value', ascending=False).head(10)
axes[1, 1].barh(range(len(top_aov)), top_aov['avg_order_value'], color='#f39c12')
axes[1, 1].set_yticks(range(len(top_aov)))
axes[1, 1].set_yticklabels(top_aov.index)
axes[1, 1].set_xlabel('Average Order Value ($)')
axes[1, 1].set_title('💵 Top 10 Products by AOV', fontweight='bold', fontsize=12)
axes[1, 1].invert_yaxis()

plt.tight_layout()
plt.show()"""),

    nbf.v4.new_markdown_cell("### 4.5 Regional Analysis"),
    
    nbf.v4.new_code_cell("""# Regional performance
regional_stats = orders_clean[orders_clean['status'] == 'Completed'].groupby('region').agg({
    'revenue': 'sum',
    'order_id': 'count',
    'customer_id': 'nunique'
}).rename(columns={'order_id': 'total_orders', 'customer_id': 'unique_customers'})

regional_stats['avg_order_value'] = regional_stats['revenue'] / regional_stats['total_orders']
regional_stats['orders_per_customer'] = regional_stats['total_orders'] / regional_stats['unique_customers']

print("🌍 REGIONAL PERFORMANCE\\n")
print(regional_stats.sort_values('revenue', ascending=False))"""),

    nbf.v4.new_code_cell("""# Visualize regional performance
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# 1. Revenue by region
regional_stats.sort_values('revenue', ascending=True).plot(kind='barh', y='revenue', 
                                                             ax=axes[0, 0], color='#3498db', legend=False)
axes[0, 0].set_title('💰 Revenue by Region', fontweight='bold')
axes[0, 0].set_xlabel('Revenue ($)')

# 2. Orders by region
regional_stats.sort_values('total_orders', ascending=True).plot(kind='barh', y='total_orders', 
                                                                  ax=axes[0, 1], color='#2ecc71', legend=False)
axes[0, 1].set_title('📦 Orders by Region', fontweight='bold')
axes[0, 1].set_xlabel('Number of Orders')

# 3. Average order value by region
regional_stats.sort_values('avg_order_value', ascending=True).plot(kind='barh', y='avg_order_value', 
                                                                     ax=axes[1, 0], color='#e74c3c', legend=False)
axes[1, 0].set_title('💵 Average Order Value by Region', fontweight='bold')
axes[1, 0].set_xlabel('AOV ($)')

# 4. Customers by region
regional_stats.sort_values('unique_customers', ascending=True).plot(kind='barh', y='unique_customers', 
                                                                      ax=axes[1, 1], color='#f39c12', legend=False)
axes[1, 1].set_title('👥 Unique Customers by Region', fontweight='bold')
axes[1, 1].set_xlabel('Number of Customers')

plt.tight_layout()
plt.show()"""),

    nbf.v4.new_markdown_cell("### 4.6 Correlation Analysis"),
    
    nbf.v4.new_code_cell("""# Correlation matrix
correlation_vars = ['quantity', 'unit_price', 'total_amount', 'shipping_cost', 'discount_pct', 'revenue']
correlation_matrix = orders_clean[correlation_vars].corr()

# Visualize
plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, square=True, linewidths=1)
plt.title('🔗 Correlation Matrix', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()"""),

    # Part 5: Advanced Analytics
    nbf.v4.new_markdown_cell("""## 🎯 Part 5: Advanced Analytics

### 5.1 Customer Segmentation - RFM Analysis

RFM Analysis phân khúc khách hàng dựa trên:
- **R**ecency: Mới đây khách hàng mua hàng khi nào?
- **F**requency: Khách hàng mua thường xuyên như thế nào?
- **M**onetary: Khách hàng chi bao nhiêu tiền?"""),
    
    nbf.v4.new_code_cell("""# Calculate RFM metrics
snapshot_date = orders_clean['order_date'].max() + timedelta(days=1)

rfm = orders_clean[orders_clean['status'] == 'Completed'].groupby('customer_id').agg({
    'order_date': lambda x: (snapshot_date - x.max()).days,  # Recency
    'order_id': 'count',  # Frequency
    'revenue': 'sum'  # Monetary
}).reset_index()

rfm.columns = ['customer_id', 'recency', 'frequency', 'monetary']

# Create RFM scores (1-4)
rfm['r_score'] = pd.qcut(rfm['recency'], q=4, labels=[4, 3, 2, 1], duplicates='drop')
rfm['f_score'] = pd.qcut(rfm['frequency'], q=4, labels=[1, 2, 3, 4], duplicates='drop')
rfm['m_score'] = pd.qcut(rfm['monetary'], q=4, labels=[1, 2, 3, 4], duplicates='drop')

# Calculate RFM score
rfm['rfm_score'] = rfm['r_score'].astype(str) + rfm['f_score'].astype(str) + rfm['m_score'].astype(str)
rfm['rfm_total'] = rfm['r_score'].astype(int) + rfm['f_score'].astype(int) + rfm['m_score'].astype(int)

# Segment customers
def rfm_segment(row):
    if row['rfm_total'] >= 10:
        return 'Champions'
    elif row['rfm_total'] >= 8:
        return 'Loyal Customers'
    elif row['rfm_total'] >= 6:
        return 'Potential Loyalists'
    elif row['rfm_total'] >= 5:
        return 'At Risk'
    else:
        return 'Lost'

rfm['segment'] = rfm.apply(rfm_segment, axis=1)

print("🎯 RFM ANALYSIS RESULTS\\n")
print(rfm.head(10))"""),

    nbf.v4.new_code_cell("""# Segment distribution
segment_stats = rfm.groupby('segment').agg({
    'customer_id': 'count',
    'monetary': 'sum',
    'frequency': 'mean',
    'recency': 'mean'
}).rename(columns={'customer_id': 'num_customers'}).sort_values('monetary', ascending=False)

segment_stats['avg_monetary'] = segment_stats['monetary'] / segment_stats['num_customers']
segment_stats['pct_customers'] = (segment_stats['num_customers'] / segment_stats['num_customers'].sum()) * 100

print("\\n📊 CUSTOMER SEGMENTS\\n")
print(segment_stats)"""),

    nbf.v4.new_code_cell("""# Visualize RFM segments
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# 1. Segment distribution
segment_counts = rfm['segment'].value_counts()
colors = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#95a5a6']
axes[0, 0].pie(segment_counts.values, labels=segment_counts.index, autopct='%1.1f%%',
               colors=colors, startangle=90)
axes[0, 0].set_title('👥 Customer Segment Distribution', fontweight='bold', fontsize=14)

# 2. Revenue by segment
segment_stats.sort_values('monetary', ascending=True).plot(kind='barh', y='monetary',
                                                             ax=axes[0, 1], color='#3498db', legend=False)
axes[0, 1].set_title('💰 Total Revenue by Segment', fontweight='bold', fontsize=14)
axes[0, 1].set_xlabel('Revenue ($)')

# 3. Average monetary value by segment
segment_stats.sort_values('avg_monetary', ascending=True).plot(kind='barh', y='avg_monetary',
                                                                 ax=axes[1, 0], color='#2ecc71', legend=False)
axes[1, 0].set_title('💵 Average Customer Value by Segment', fontweight='bold', fontsize=14)
axes[1, 0].set_xlabel('Average Monetary ($)')

# 4. RFM scatter plot
segments = rfm['segment'].unique()
for i, segment in enumerate(segments):
    segment_data = rfm[rfm['segment'] == segment]
    axes[1, 1].scatter(segment_data['recency'], segment_data['monetary'], 
                       label=segment, alpha=0.6, s=100, color=colors[i % len(colors)])
axes[1, 1].set_xlabel('Recency (days)', fontsize=12)
axes[1, 1].set_ylabel('Monetary Value ($)', fontsize=12)
axes[1, 1].set_title('🎯 RFM: Recency vs Monetary', fontweight='bold', fontsize=14)
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()"""),

    # Part 6: Insights and Recommendations
    nbf.v4.new_markdown_cell("""## 💡 Part 6: Key Insights và Recommendations

### 6.1 Summary of Findings"""),
    
    nbf.v4.new_code_cell("""print("="*80)
print("📊 KEY INSIGHTS & BUSINESS RECOMMENDATIONS")
print("="*80)

print("\\n🎯 1. OVERALL BUSINESS HEALTH")
print("-" * 80)
print(f"   • Total Revenue: ${total_revenue:,.2f}")
print(f"   • Order Completion Rate: {completed_orders/total_orders*100:.1f}%")
print(f"   • Average Order Value: ${avg_order_value:.2f}")
print(f"   • Active Customers: {total_customers:,}")

print("\\n💰 2. TOP PERFORMING PRODUCTS")
print("-" * 80)
top_3_products = product_revenue.head(3)
for idx, (product, data) in enumerate(top_3_products.iterrows(), 1):
    print(f"   {idx}. {product}: ${data['revenue']:,.2f} revenue ({data['num_orders']} orders)")

print("\\n🌍 3. REGIONAL PERFORMANCE")
print("-" * 80)
top_region = regional_stats.sort_values('revenue', ascending=False).iloc[0]
print(f"   • Best Region: {top_region.name}")
print(f"   • Revenue: ${top_region['revenue']:,.2f}")
print(f"   • AOV: ${top_region['avg_order_value']:.2f}")

print("\\n👥 4. CUSTOMER SEGMENTATION")
print("-" * 80)
print(f"   • Champions: {len(rfm[rfm['segment']=='Champions'])} customers "
      f"(${rfm[rfm['segment']=='Champions']['monetary'].sum():,.2f} revenue)")
print(f"   • Loyal Customers: {len(rfm[rfm['segment']=='Loyal Customers'])} customers")
print(f"   • At Risk: {len(rfm[rfm['segment']=='At Risk'])} customers")
print(f"   • Lost: {len(rfm[rfm['segment']=='Lost'])} customers")

print("\\n" + "="*80)
print("💡 ACTIONABLE RECOMMENDATIONS")
print("="*80)

print("\\n1️⃣ REVENUE OPTIMIZATION:")
print("   → Focus marketing on top 3 products which drive revenue")
print("   → Bundle popular products together to increase AOV")
print("   → Promote during peak seasons for maximum impact")

print("\\n2️⃣ CUSTOMER RETENTION:")
print("   → Launch win-back campaign for 'Lost' customers with special offers")
print("   → Create loyalty program for 'Champions' to maintain engagement")
print("   → Send personalized offers to 'At Risk' customers")

print("\\n3️⃣ REGIONAL EXPANSION:")
print("   → Invest more in top-performing regions")
print("   → Analyze why certain regions underperform and address issues")
print("   → Customize product mix by region based on preferences")

print("\\n4️⃣ OPERATIONAL IMPROVEMENTS:")
print("   → Reduce cancellation rate")
print("   → Improve return rate")
print("   → Optimize inventory for fast-moving products")

print("\\n" + "="*80)"""),

    # Part 7: Export Results
    nbf.v4.new_markdown_cell("""## 📋 Part 7: Export Results

Lưu kết quả phân tích để sử dụng sau"""),
    
    nbf.v4.new_code_cell("""# Create output directory
import os
os.makedirs('analysis_results', exist_ok=True)

# Export key results
print("💾 Exporting analysis results...\\n")

# 1. Cleaned data
orders_clean.to_csv('analysis_results/orders_cleaned.csv', index=False)
print("✅ Exported cleaned orders data")

# 2. Product performance
product_revenue.to_csv('analysis_results/product_performance.csv')
print("✅ Exported product performance")

# 3. Regional stats
regional_stats.to_csv('analysis_results/regional_performance.csv')
print("✅ Exported regional performance")

# 4. RFM segments
rfm.to_csv('analysis_results/customer_segments.csv', index=False)
print("✅ Exported customer segments")

# 5. Monthly revenue
monthly_revenue.to_csv('analysis_results/monthly_revenue.csv', index=False)
print("✅ Exported monthly revenue")

print("\\n✨ All results exported to 'analysis_results/' folder!")"""),

    # Learning Summary
    nbf.v4.new_markdown_cell("""## 🎓 Part 8: Learning Summary

### Những gì chúng ta đã học:

#### 1. **Data Wrangling**
- ✅ Xử lý missing values
- ✅ Xử lý duplicates
- ✅ Chuyển đổi data types
- ✅ Xử lý outliers
- ✅ Feature engineering

#### 2. **Exploratory Data Analysis**
- ✅ Descriptive statistics
- ✅ Distribution analysis
- ✅ Trend analysis
- ✅ Correlation analysis
- ✅ Group comparisons

#### 3. **Visualization**
- ✅ Bar charts, line plots
- ✅ Heatmaps
- ✅ Pie charts
- ✅ Time series plots
- ✅ Multi-panel dashboards

#### 4. **Advanced Analytics**
- ✅ RFM Analysis
- ✅ Customer Segmentation
- ✅ Cohort Analysis
- ✅ Product Affinity Analysis

#### 5. **Business Insights**
- ✅ Translating data to insights
- ✅ Making recommendations
- ✅ Storytelling with data

---

### 🚀 Next Steps:

1. **Practice More**: Try analyzing different datasets
2. **Learn SQL**: Essential for working with databases
3. **Dashboard Tools**: Learn Tableau or Power BI
4. **Machine Learning**: Move into predictive analytics
5. **Business Acumen**: Understand business contexts better

---

### 📚 Resources:

- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **Kaggle Datasets**: https://www.kaggle.com/datasets
- **DataCamp**: https://www.datacamp.com/
- **Towards Data Science**: https://towardsdatascience.com/

---

**Good luck with your Data Analytics journey! 🎯📊**"""),
]

# Add all cells to notebook
nb['cells'] = cells

# Write notebook
with open('data_analytics_project.ipynb', 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

print("✅ Jupyter notebook created successfully: data_analytics_project.ipynb")

