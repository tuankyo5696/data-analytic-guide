# 📋 Data Analytics Cheatsheet

## 🐍 Python & Pandas Quick Reference

### Pandas Basics

```python
import pandas as pd
import numpy as np

# Reading Data
df = pd.read_csv('file.csv')
df = pd.read_excel('file.xlsx')
df = pd.read_sql('SELECT * FROM table', connection)

# Quick View
df.head()                    # First 5 rows
df.tail()                    # Last 5 rows
df.info()                    # Data types & missing values
df.describe()                # Statistical summary
df.shape                     # (rows, columns)
df.columns                   # Column names
df.dtypes                    # Data types

# Selecting Data
df['col']                    # Single column (Series)
df[['col1', 'col2']]         # Multiple columns (DataFrame)
df.iloc[0]                   # First row by position
df.iloc[0:5, 0:3]            # Slice rows & columns by position
df.loc[0]                    # First row by label
df.loc[df['col'] > 5]        # Conditional selection

# Filtering
df[df['col'] > 100]                                    # Single condition
df[(df['col'] > 100) & (df['col2'] < 200)]            # AND
df[(df['col'] > 100) | (df['col2'] == 'value')]       # OR
df[df['col'].isin(['A', 'B', 'C'])]                   # In list
df[df['col'].str.contains('text')]                    # Contains text

# Sorting
df.sort_values('col')                                  # Ascending
df.sort_values('col', ascending=False)                 # Descending
df.sort_values(['col1', 'col2'], ascending=[True, False])  # Multiple

# Grouping & Aggregation
df.groupby('col')['value'].sum()
df.groupby('col')['value'].mean()
df.groupby('col').agg({'value': ['sum', 'mean', 'count']})
df.groupby(['col1', 'col2'])['value'].sum()

# Adding/Modifying Columns
df['new_col'] = df['col1'] + df['col2']
df['new_col'] = df['col'].apply(lambda x: x * 2)
df['new_col'] = np.where(df['col'] > 10, 'High', 'Low')

# Missing Values
df.isnull().sum()                    # Count missing values
df.dropna()                          # Drop rows with any missing
df.dropna(subset=['col'])            # Drop rows with missing in specific column
df.fillna(0)                         # Fill with 0
df.fillna(df.mean())                 # Fill with mean
df.fillna(method='ffill')            # Forward fill
df.fillna(method='bfill')            # Backward fill

# Duplicates
df.duplicated().sum()                # Count duplicates
df.drop_duplicates()                 # Remove duplicates
df.drop_duplicates(subset=['col'])   # Based on specific column

# Merging
pd.merge(df1, df2, on='key')                      # Inner join
pd.merge(df1, df2, on='key', how='left')          # Left join
pd.merge(df1, df2, on='key', how='right')         # Right join
pd.merge(df1, df2, on='key', how='outer')         # Outer join
pd.concat([df1, df2])                             # Vertical stack
pd.concat([df1, df2], axis=1)                     # Horizontal stack

# Reshaping
df.pivot_table(values='value', index='row', columns='col', aggfunc='sum')
df.melt(id_vars=['id'], value_vars=['col1', 'col2'])
df.transpose()

# String Operations
df['col'].str.lower()                # Lowercase
df['col'].str.upper()                # Uppercase
df['col'].str.strip()                # Remove whitespace
df['col'].str.replace('old', 'new')  # Replace text
df['col'].str.split(' ')             # Split string
df['col'].str.contains('text')       # Check if contains

# Date Operations
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['dayofweek'] = df['date'].dt.dayofweek
df['quarter'] = df['date'].dt.quarter

# Export
df.to_csv('file.csv', index=False)
df.to_excel('file.xlsx', index=False)
df.to_sql('table_name', connection, if_exists='replace')
```

---

## 📊 Statistics Formulas

### Descriptive Statistics

```python
# Central Tendency
mean = df['col'].mean()              # Average
median = df['col'].median()          # Middle value
mode = df['col'].mode()[0]           # Most common

# Dispersion
std = df['col'].std()                # Standard deviation
var = df['col'].var()                # Variance
range_val = df['col'].max() - df['col'].min()
IQR = df['col'].quantile(0.75) - df['col'].quantile(0.25)

# Distribution
skew = df['col'].skew()              # Skewness
kurt = df['col'].kurtosis()          # Kurtosis

# Percentiles
q25 = df['col'].quantile(0.25)       # 25th percentile
q50 = df['col'].quantile(0.50)       # 50th percentile (median)
q75 = df['col'].quantile(0.75)       # 75th percentile
q95 = df['col'].quantile(0.95)       # 95th percentile
```

### Correlation

```python
# Pearson Correlation (linear)
corr = df['col1'].corr(df['col2'])

# Correlation Matrix
corr_matrix = df.corr()

# Spearman Correlation (rank-based)
from scipy.stats import spearmanr
corr, p_value = spearmanr(df['col1'], df['col2'])
```

### Hypothesis Testing

```python
from scipy import stats

# T-test (compare two groups)
t_stat, p_value = stats.ttest_ind(group1, group2)

# Paired T-test
t_stat, p_value = stats.ttest_rel(before, after)

# ANOVA (compare multiple groups)
f_stat, p_value = stats.f_oneway(group1, group2, group3)

# Chi-square test (categorical)
chi2, p_value, dof, expected = stats.chi2_contingency(crosstab)

# Interpretation
if p_value < 0.05:
    print("Statistically significant")
else:
    print("Not statistically significant")
```

---

## 📈 Data Visualization

### Matplotlib

```python
import matplotlib.pyplot as plt

# Line Chart
plt.plot(x, y)
plt.title('Title')
plt.xlabel('X Label')
plt.ylabel('Y Label')
plt.show()

# Bar Chart
plt.bar(x, y)
plt.barh(x, y)  # Horizontal

# Scatter Plot
plt.scatter(x, y)

# Histogram
plt.hist(data, bins=30)

# Pie Chart
plt.pie(sizes, labels=labels, autopct='%1.1f%%')

# Multiple Subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes[0, 0].plot(x, y)
axes[0, 1].bar(x, y)
axes[1, 0].scatter(x, y)
axes[1, 1].hist(data)
```

### Seaborn

```python
import seaborn as sns

# Set Style
sns.set_style('whitegrid')
sns.set_palette('husl')

# Distribution Plots
sns.histplot(data=df, x='col')
sns.kdeplot(data=df, x='col')
sns.boxplot(data=df, x='category', y='value')
sns.violinplot(data=df, x='category', y='value')

# Categorical Plots
sns.countplot(data=df, x='category')
sns.barplot(data=df, x='category', y='value')

# Relationship Plots
sns.scatterplot(data=df, x='col1', y='col2', hue='category')
sns.lineplot(data=df, x='date', y='value')
sns.regplot(data=df, x='col1', y='col2')

# Matrix Plots
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')

# Multiple Variables
sns.pairplot(df, hue='category')
sns.jointplot(data=df, x='col1', y='col2', kind='reg')
```

---

## 🔢 Key Metrics & KPIs

### E-commerce Metrics

```python
# Revenue Metrics
total_revenue = df['revenue'].sum()
average_order_value = df['revenue'].mean()
revenue_per_customer = df.groupby('customer_id')['revenue'].sum().mean()

# Customer Metrics
total_customers = df['customer_id'].nunique()
new_customers = df[df['first_purchase'] == True]['customer_id'].count()
repeat_customers = df[df['purchase_count'] > 1]['customer_id'].nunique()

# Retention Rate
retention_rate = repeat_customers / total_customers * 100

# Churn Rate
churned_customers = df[df['days_since_last_order'] > 90]['customer_id'].nunique()
churn_rate = churned_customers / total_customers * 100

# Customer Lifetime Value (CLV)
avg_order_value = df['revenue'].mean()
avg_purchase_frequency = df.groupby('customer_id')['order_id'].count().mean()
avg_customer_lifespan = 3  # years (estimate)
clv = avg_order_value * avg_purchase_frequency * avg_customer_lifespan

# Conversion Rate
conversion_rate = df['conversions'].sum() / df['visitors'].sum() * 100

# Cart Abandonment Rate
abandonment_rate = (df['carts_created'].sum() - df['orders'].sum()) / df['carts_created'].sum() * 100
```

### Growth Metrics

```python
# Month-over-Month Growth
current_month = df[df['month'] == 'current']['revenue'].sum()
previous_month = df[df['month'] == 'previous']['revenue'].sum()
mom_growth = (current_month - previous_month) / previous_month * 100

# Year-over-Year Growth
current_year = df[df['year'] == 2024]['revenue'].sum()
previous_year = df[df['year'] == 2023]['revenue'].sum()
yoy_growth = (current_year - previous_year) / previous_year * 100

# Compound Annual Growth Rate (CAGR)
beginning_value = df[df['year'] == start_year]['revenue'].sum()
ending_value = df[df['year'] == end_year]['revenue'].sum()
n_years = end_year - start_year
cagr = (ending_value / beginning_value) ** (1/n_years) - 1
```

---

## 🎯 RFM Analysis Template

```python
# Calculate RFM
snapshot_date = df['order_date'].max() + pd.Timedelta(days=1)

rfm = df.groupby('customer_id').agg({
    'order_date': lambda x: (snapshot_date - x.max()).days,  # Recency
    'order_id': 'count',                                      # Frequency
    'revenue': 'sum'                                          # Monetary
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

# Create Scores (1-5)
rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])

# Combined Score
rfm['RFM_Score'] = (rfm['R_Score'].astype(str) + 
                    rfm['F_Score'].astype(str) + 
                    rfm['M_Score'].astype(str))

# Segment Definitions
segments = {
    'Champions': ['555', '554', '544', '545', '454', '455', '445'],
    'Loyal': ['543', '444', '435', '355', '354', '345', '344', '335'],
    'Potential Loyalist': ['553', '551', '552', '541', '542', '533', '532', '531'],
    'New Customers': ['512', '511', '422', '421', '412', '411', '311'],
    'Promising': ['525', '524', '523', '522', '521', '515', '514', '513'],
    'Need Attention': ['535', '534', '443', '434', '343', '334', '325', '324'],
    'About To Sleep': ['331', '321', '312', '221', '213', '231', '241', '251'],
    'At Risk': ['255', '254', '245', '244', '253', '252', '243', '242', '235', '234'],
    'Cannot Lose Them': ['155', '154', '144', '214', '215', '115', '114', '113'],
    'Hibernating': ['332', '322', '233', '232', '223', '222', '132', '123', '122', '212', '211'],
    'Lost': ['111', '112', '121', '131', '141', '151']
}

def assign_segment(score):
    for segment, scores in segments.items():
        if score in scores:
            return segment
    return 'Others'

rfm['Segment'] = rfm['RFM_Score'].apply(assign_segment)
```

---

## 📅 Date/Time Operations

```python
# Convert to datetime
df['date'] = pd.to_datetime(df['date'])

# Extract components
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['hour'] = df['date'].dt.hour
df['minute'] = df['date'].dt.minute
df['dayofweek'] = df['date'].dt.dayofweek  # 0=Monday, 6=Sunday
df['dayname'] = df['date'].dt.day_name()
df['quarter'] = df['date'].dt.quarter
df['week'] = df['date'].dt.isocalendar().week

# Date arithmetic
df['next_week'] = df['date'] + pd.Timedelta(days=7)
df['previous_month'] = df['date'] - pd.DateOffset(months=1)
df['days_diff'] = (df['end_date'] - df['start_date']).dt.days

# Date ranges
date_range = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
month_range = pd.date_range(start='2024-01-01', periods=12, freq='M')

# Resampling (time series)
df.set_index('date', inplace=True)
daily = df.resample('D').sum()      # Daily
weekly = df.resample('W').sum()     # Weekly
monthly = df.resample('M').sum()    # Monthly
quarterly = df.resample('Q').sum()  # Quarterly

# Rolling calculations
df['ma_7'] = df['value'].rolling(window=7).mean()
df['ma_30'] = df['value'].rolling(window=30).mean()
```

---

## 🔍 Data Quality Checks

```python
# Completeness
missing_pct = df.isnull().sum() / len(df) * 100
print(missing_pct[missing_pct > 0])

# Duplicates
print(f"Duplicates: {df.duplicated().sum()}")

# Data Types
print(df.dtypes)

# Value Ranges (detect anomalies)
print(df.describe())

# Unique Values
for col in df.columns:
    print(f"{col}: {df[col].nunique()} unique values")

# Outliers (IQR method)
Q1 = df['col'].quantile(0.25)
Q3 = df['col'].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df['col'] < Q1 - 1.5*IQR) | (df['col'] > Q3 + 1.5*IQR)]
print(f"Outliers: {len(outliers)}")

# Check for negative values (when they shouldn't exist)
negative = df[df['price'] < 0]
print(f"Negative values: {len(negative)}")

# Check date ranges
print(f"Date range: {df['date'].min()} to {df['date'].max()}")
```

---

## 🚀 Performance Optimization

```python
# Use categorical for repeated strings
df['category'] = df['category'].astype('category')

# Use smaller numeric types
df['quantity'] = df['quantity'].astype('int16')  # Instead of int64

# Read only needed columns
df = pd.read_csv('file.csv', usecols=['col1', 'col2', 'col3'])

# Use chunks for large files
chunks = pd.read_csv('large_file.csv', chunksize=10000)
for chunk in chunks:
    process(chunk)

# Vectorized operations (avoid loops)
# Bad
for i in range(len(df)):
    df.loc[i, 'new_col'] = df.loc[i, 'col1'] * df.loc[i, 'col2']

# Good
df['new_col'] = df['col1'] * df['col2']

# Use query() for filtering
df.query('price > 100 and category == "Electronics"')

# Reset index after operations
df.reset_index(drop=True, inplace=True)
```

---

## 💡 Common Patterns

### Calculate Percentage of Total

```python
df['pct_of_total'] = df['value'] / df['value'].sum() * 100
```

### Rank Items

```python
df['rank'] = df['value'].rank(ascending=False)
```

### Create Age Groups/Bins

```python
df['age_group'] = pd.cut(df['age'], 
                         bins=[0, 18, 35, 50, 65, 100],
                         labels=['<18', '18-35', '36-50', '51-65', '65+'])
```

### Moving Average

```python
df['ma_7'] = df['value'].rolling(window=7).mean()
```

### Cumulative Sum

```python
df['cumsum'] = df['value'].cumsum()
```

### Percentage Change

```python
df['pct_change'] = df['value'].pct_change() * 100
```

### Lag/Lead Values

```python
df['previous_value'] = df['value'].shift(1)   # Lag
df['next_value'] = df['value'].shift(-1)      # Lead
```

### Running Total by Group

```python
df['running_total'] = df.groupby('category')['value'].cumsum()
```

---

## 📊 Common Business Calculations

### Profit Margin

```python
df['profit_margin'] = (df['revenue'] - df['cost']) / df['revenue'] * 100
```

### Growth Rate

```python
df['growth_rate'] = (df['current'] - df['previous']) / df['previous'] * 100
```

### Market Share

```python
df['market_share'] = df['company_sales'] / df['total_market_sales'] * 100
```

### Index (Base = 100)

```python
base_value = df.iloc[0]['value']
df['index'] = (df['value'] / base_value) * 100
```

### Conversion Rate

```python
conversion_rate = df['conversions'] / df['visitors'] * 100
```

### Average Order Value

```python
aov = df['total_revenue'] / df['number_of_orders']
```

---

## 🎯 SQL Cheatsheet

```sql
-- Select
SELECT column1, column2 FROM table;
SELECT * FROM table WHERE condition;
SELECT DISTINCT column FROM table;

-- Aggregations
SELECT COUNT(*) FROM table;
SELECT SUM(column) FROM table;
SELECT AVG(column) FROM table;
SELECT MIN(column), MAX(column) FROM table;

-- Group By
SELECT category, SUM(revenue) as total_revenue
FROM orders
GROUP BY category
ORDER BY total_revenue DESC;

-- Having (filter after grouping)
SELECT category, SUM(revenue) as total_revenue
FROM orders
GROUP BY category
HAVING SUM(revenue) > 10000;

-- Joins
SELECT a.*, b.column
FROM table_a a
INNER JOIN table_b b ON a.id = b.id;

LEFT JOIN, RIGHT JOIN, FULL OUTER JOIN

-- Subqueries
SELECT *
FROM orders
WHERE customer_id IN (
    SELECT customer_id 
    FROM customers 
    WHERE segment = 'VIP'
);

-- Window Functions
SELECT 
    customer_id,
    order_date,
    revenue,
    SUM(revenue) OVER (PARTITION BY customer_id ORDER BY order_date) as running_total,
    ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) as recent_rank
FROM orders;

-- Date Functions
SELECT 
    DATE_TRUNC('month', order_date) as month,
    SUM(revenue) as monthly_revenue
FROM orders
GROUP BY month;

-- Case When
SELECT 
    product,
    CASE 
        WHEN price > 1000 THEN 'Expensive'
        WHEN price > 500 THEN 'Medium'
        ELSE 'Cheap'
    END as price_category
FROM products;
```

---

## 🎓 Interview Formula Sheet

### Statistics

- **Mean**: μ = Σx / n
- **Variance**: σ² = Σ(x - μ)² / n
- **Standard Deviation**: σ = √(σ²)
- **Correlation**: r = Σ((x - x̄)(y - ȳ)) / √(Σ(x - x̄)² Σ(y - ȳ)²)
- **Z-Score**: z = (x - μ) / σ
- **Coefficient of Variation**: CV = (σ / μ) × 100%

### Business Metrics

- **Growth Rate**: ((New - Old) / Old) × 100%
- **Profit Margin**: ((Revenue - Cost) / Revenue) × 100%
- **ROI**: ((Gain - Cost) / Cost) × 100%
- **Churn Rate**: (Customers Lost / Total Customers) × 100%
- **Retention Rate**: ((Customers at End - New Customers) / Customers at Start) × 100%
- **CLV**: Average Order Value × Purchase Frequency × Customer Lifespan

---

## 💻 Useful Code Snippets

### Quick Data Profiling

```python
def profile_data(df):
    print(f"Shape: {df.shape}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nMissing Values:\n{df.isnull().sum()}")
    print(f"\nDuplicates: {df.duplicated().sum()}")
    print(f"\nNumeric Summary:\n{df.describe()}")
    print(f"\nMemory Usage: {df.memory_usage().sum() / 1024**2:.2f} MB")
```

### Remove Outliers

```python
def remove_outliers(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    return df[(df[column] >= lower) & (df[column] <= upper)]
```

### Calculate Business Days

```python
from pandas.tseries.offsets import BDay

df['business_days'] = df['end_date'] - df['start_date']
df['business_days'] = df['business_days'] / BDay(1)
```

---

## 🎯 Remember

- **Start with the business question**
- **Clean data thoroughly**
- **Visualize early and often**
- **Tell a story with insights**
- **Document your work**
- **Version control everything**

---

**Happy Analyzing! 📊✨**

