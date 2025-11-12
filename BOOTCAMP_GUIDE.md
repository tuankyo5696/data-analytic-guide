

---

## 📖 Table of Contents

1. [Course Overview](#course-overview)
2. [Module 1: Python Programming for Data Analysis](#module-1-python)
3. [Module 2: Statistics for Data Science](#module-2-statistics)
4. [Module 3: Feature Engineering & Data Preprocessing](#module-3-feature-engineering)
5. [Module 4: Exploratory Data Analysis (EDA)](#module-4-eda)
6. [Module 5: SQL for Data Analysts](#module-5-sql)
7. [Module 6: Power BI for Visualization & Reporting](#module-6-powerbi)
8. [Module 7: Tableau for Data Visualization](#module-7-tableau)
9. [Module 8: Real-World Projects](#module-8-projects)
10. [Learning Roadmap](#learning-roadmap)
11. [Resources & Tools](#resources-tools)

---

## 📊 Course Overview {#course-overview}

### **Mục Tiêu Khóa Học**

Trở thành Data Analyst chuyên nghiệp với đầy đủ kỹ năng:
- ✅ Xử lý và phân tích dữ liệu với Python
- ✅ Áp dụng thống kê trong phân tích
- ✅ Làm sạch và chuẩn bị dữ liệu
- ✅ Truy vấn dữ liệu với SQL
- ✅ Tạo dashboard và báo cáo với Power BI & Tableau
- ✅ Hoàn thành các dự án thực tế



---

## 🐍 Module 1: Python Programming for Data Analysis {#module-1-python}

### **1.1 Python Basics**

#### A. Python Fundamentals

```python
# Variables and Data Types
name = "Data Analyst"          # String
age = 25                        # Integer
salary = 75000.50              # Float
is_employed = True             # Boolean

# Type checking
print(type(name))

# Type conversion
age_str = str(age)
salary_int = int(salary)
```

#### B. Data Structures

```python
# Lists (Mutable, Ordered)
products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor']
products.append('Webcam')
products.remove('Mouse')
first_product = products[0]

# Tuples (Immutable, Ordered)
coordinates = (40.7128, -74.0060)

# Dictionaries (Key-Value Pairs)
employee = {
    'name': 'John Doe',
    'position': 'Data Analyst',
    'salary': 75000,
    'department': 'Analytics'
}
print(employee['name'])
employee['salary'] = 80000

# Sets (Unique, Unordered)
unique_categories = {'Electronics', 'Accessories', 'Home Office'}
unique_categories.add('Furniture')
```

#### C. Control Flow

```python
# If-Else Statements
price = 150
if price > 100:
    print("Expensive")
elif price > 50:
    print("Medium")
else:
    print("Cheap")

# For Loops
for product in products:
    print(f"Product: {product}")

# While Loops
count = 0
while count < 5:
    print(count)
    count += 1

# List Comprehensions (Pythonic way)
prices = [10, 25, 50, 100, 200]
expensive = [p for p in prices if p > 50]
prices_with_tax = [p * 1.1 for p in prices]
```

#### D. Functions

```python
def calculate_discount(price, discount_pct):
    """
    Calculate final price after discount
    
    Parameters:
    -----------
    price : float
        Original price
    discount_pct : float
        Discount percentage (0-100)
    
    Returns:
    --------
    float : Final price after discount
    """
    discount_amount = price * (discount_pct / 100)
    final_price = price - discount_amount
    return final_price

# Usage
final_price = calculate_discount(100, 20)
print(f"Final price: ${final_price}")

# Lambda Functions (Anonymous)
square = lambda x: x ** 2
add = lambda x, y: x + y

# Map, Filter, Reduce
prices = [10, 20, 30, 40, 50]
doubled = list(map(lambda x: x * 2, prices))
high_prices = list(filter(lambda x: x > 25, prices))
```

#### 🎯 **Exercise 1.1: Python Basics**

```python
"""
1. Create a function to calculate BMI (weight / height^2)
2. Create a function to check if a number is prime
3. Create a function to find the most common element in a list
4. Use list comprehension to create a list of squares from 1-100
5. Create a dictionary to store student grades and calculate average
"""

# Your solutions here:
```

---

### **1.2 NumPy for Numerical Computing**

```python
import numpy as np

# Creating Arrays
arr = np.array([1, 2, 3, 4, 5])
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
zeros = np.zeros((3, 4))
ones = np.ones((2, 3))
range_arr = np.arange(0, 10, 2)  # [0, 2, 4, 6, 8]
linspace = np.linspace(0, 1, 5)  # [0, 0.25, 0.5, 0.75, 1]

# Array Properties
print(arr.shape)      # (5,)
print(arr.dtype)      # int64
print(arr.ndim)       # 1 (dimension)
print(arr.size)       # 5 (total elements)

# Array Operations
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

addition = arr1 + arr2           # [5, 7, 9]
multiplication = arr1 * arr2      # [4, 10, 18]
scalar_mult = arr1 * 2            # [2, 4, 6]

# Statistical Operations
data = np.array([10, 20, 30, 40, 50])
mean = np.mean(data)              # 30.0
median = np.median(data)          # 30.0
std = np.std(data)                # Standard deviation
var = np.var(data)                # Variance
sum_total = np.sum(data)          # 150
cumsum = np.cumsum(data)          # [10, 30, 60, 100, 150]

# Array Indexing and Slicing
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print(arr[0])          # First element: 0
print(arr[-1])         # Last element: 9
print(arr[2:5])        # [2, 3, 4]
print(arr[::2])        # Every second element

# 2D Array Indexing
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(arr_2d[0, 0])    # 1
print(arr_2d[1, 2])    # 6
print(arr_2d[:, 0])    # First column [1, 4, 7]
print(arr_2d[0, :])    # First row [1, 2, 3]

# Boolean Indexing
data = np.array([10, 25, 30, 45, 50])
mask = data > 30
filtered = data[mask]   # [45, 50]

# Reshaping
arr = np.arange(12)
reshaped = arr.reshape(3, 4)    # 3x4 array
flattened = reshaped.flatten()  # Back to 1D

# Random Numbers
random_arr = np.random.rand(5)           # Uniform [0, 1)
random_int = np.random.randint(1, 100, 10)  # 10 random integers
normal = np.random.randn(1000)           # Normal distribution

# Linear Algebra
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

dot_product = np.dot(A, B)      # Matrix multiplication
transpose = A.T                  # Transpose
inverse = np.linalg.inv(A)       # Inverse
determinant = np.linalg.det(A)   # Determinant
```

#### 🎯 **Exercise 1.2: NumPy**

```python
"""
1. Create a 5x5 array with random integers between 1-100
2. Calculate mean, median, std for each row
3. Find all elements greater than 50
4. Normalize the array (subtract mean, divide by std)
5. Create a correlation matrix for multiple arrays
"""

# Your solutions here:
```

---

### **1.3 Pandas for Data Manipulation**

#### A. Series and DataFrames

```python
import pandas as pd

# Creating Series
prices = pd.Series([100, 200, 150, 300], 
                   index=['Product A', 'Product B', 'Product C', 'Product D'])
print(prices['Product A'])  # 100

# Creating DataFrames
data = {
    'product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor'],
    'price': [999, 25, 75, 350],
    'quantity': [10, 50, 30, 15],
    'category': ['Electronics', 'Accessories', 'Accessories', 'Electronics']
}
df = pd.DataFrame(data)

# From CSV
df = pd.read_csv('data.csv')
df = pd.read_csv('data.csv', sep=';', encoding='utf-8')

# From Excel
df = pd.read_excel('data.xlsx', sheet_name='Sheet1')

# From SQL
import sqlite3
conn = sqlite3.connect('database.db')
df = pd.read_sql('SELECT * FROM orders', conn)
```

#### B. Exploring DataFrames

```python
# Basic Info
df.head(10)              # First 10 rows
df.tail(5)               # Last 5 rows
df.sample(5)             # Random 5 rows
df.shape                 # (rows, columns)
df.info()                # Data types, memory
df.describe()            # Statistical summary
df.columns               # Column names
df.dtypes                # Data types
df.index                 # Index

# Quick Stats
df['price'].mean()
df['price'].median()
df['price'].mode()
df['price'].std()
df['price'].min()
df['price'].max()
df['price'].quantile(0.75)

# Value Counts
df['category'].value_counts()
df['category'].value_counts(normalize=True)  # Percentages
```

#### C. Selecting Data

```python
# Column Selection
df['product']                    # Single column (Series)
df[['product', 'price']]         # Multiple columns (DataFrame)

# Row Selection
df.iloc[0]                       # First row by position
df.iloc[0:5]                     # First 5 rows
df.iloc[[0, 2, 4]]              # Specific rows
df.loc[0]                        # By label

# Specific cells
df.iloc[0, 1]                    # Row 0, Column 1
df.at[0, 'price']                # Fastest for single value
df.iat[0, 1]                     # Fastest for single value by position

# Conditional Selection
df[df['price'] > 100]
df[(df['price'] > 100) & (df['quantity'] > 20)]
df[df['category'].isin(['Electronics', 'Accessories'])]
df[df['product'].str.contains('Laptop')]

# Query Method
df.query('price > 100 and category == "Electronics"')
```

#### D. Data Manipulation

```python
# Adding Columns
df['revenue'] = df['price'] * df['quantity']
df['profit_margin'] = (df['price'] - df['cost']) / df['price']

# Applying Functions
df['price_category'] = df['price'].apply(lambda x: 'High' if x > 500 else 'Low')

def categorize_price(price):
    if price > 500:
        return 'Expensive'
    elif price > 100:
        return 'Medium'
    else:
        return 'Cheap'

df['price_category'] = df['price'].apply(categorize_price)

# Map (for replacing values)
category_map = {'Electronics': 'E', 'Accessories': 'A'}
df['category_code'] = df['category'].map(category_map)

# Replace
df['category'].replace('Electronics', 'Tech', inplace=True)

# Rename Columns
df.rename(columns={'product': 'product_name', 'price': 'unit_price'}, inplace=True)

# Drop Columns
df.drop(['column1', 'column2'], axis=1, inplace=True)

# Drop Rows
df.drop([0, 1, 2], axis=0, inplace=True)
```

#### E. Grouping and Aggregation

```python
# Simple GroupBy
category_revenue = df.groupby('category')['revenue'].sum()

# Multiple Aggregations
summary = df.groupby('category').agg({
    'revenue': ['sum', 'mean', 'count'],
    'quantity': 'sum',
    'price': ['min', 'max', 'mean']
})

# Custom Aggregations
def range_calc(x):
    return x.max() - x.min()

df.groupby('category')['price'].agg(['min', 'max', range_calc])

# Multiple Grouping Keys
df.groupby(['category', 'region'])['revenue'].sum()

# GroupBy with Transform (keep original shape)
df['category_mean_price'] = df.groupby('category')['price'].transform('mean')

# Filter Groups
high_revenue = df.groupby('category').filter(lambda x: x['revenue'].sum() > 10000)
```

#### F. Sorting

```python
# Sort by Column
df.sort_values('price', ascending=False)
df.sort_values(['category', 'price'], ascending=[True, False])

# Sort by Index
df.sort_index()

# Get top N
top_10 = df.nlargest(10, 'revenue')
bottom_10 = df.nsmallest(10, 'price')
```

#### G. Merging and Joining

```python
# Merge (SQL-style joins)
merged = pd.merge(orders, products, on='product_id', how='inner')
merged = pd.merge(orders, products, on='product_id', how='left')
merged = pd.merge(orders, products, on='product_id', how='right')
merged = pd.merge(orders, products, on='product_id', how='outer')

# Join (on index)
combined = df1.join(df2, how='inner')

# Concat (stack dataframes)
vertical = pd.concat([df1, df2], axis=0)      # Stack vertically
horizontal = pd.concat([df1, df2], axis=1)    # Stack horizontally

# Append (add rows)
df_new = df.append(new_row, ignore_index=True)
```

#### H. Pivot Tables

```python
# Pivot Table
pivot = df.pivot_table(
    values='revenue',
    index='category',
    columns='region',
    aggfunc='sum',
    fill_value=0
)

# Multiple Values
pivot = df.pivot_table(
    values=['revenue', 'quantity'],
    index='category',
    columns='region',
    aggfunc='sum'
)

# Multiple Aggregations
pivot = df.pivot_table(
    values='revenue',
    index='category',
    columns='region',
    aggfunc=['sum', 'mean', 'count']
)

# CrossTab
crosstab = pd.crosstab(df['category'], df['region'], values=df['revenue'], aggfunc='sum')
```

#### 🎯 **Exercise 1.3: Pandas**

```python
"""
Complete Data Analysis Exercise:

1. Load the orders.csv, customers.csv, products.csv
2. Merge them into one comprehensive dataset
3. Calculate:
   - Total revenue by category
   - Average order value by region
   - Top 10 customers by total spent
   - Month-over-month growth rate
4. Create a pivot table: Category vs Region with Revenue
5. Export results to Excel with multiple sheets
"""

# Your solutions here:
```

---

### **1.4 Advanced Pandas Operations**

#### A. Handling Missing Data

```python
# Detect Missing
df.isnull().sum()
df.isnull().sum() / len(df) * 100  # Percentage

# Drop Missing
df.dropna()                        # Drop rows with any missing
df.dropna(how='all')               # Drop only if all values are missing
df.dropna(subset=['price'])        # Drop if price is missing
df.dropna(thresh=3)                # Keep rows with at least 3 non-null values

# Fill Missing
df.fillna(0)                       # Fill with 0
df.fillna(method='ffill')          # Forward fill
df.fillna(method='bfill')          # Backward fill
df['price'].fillna(df['price'].mean())  # Fill with mean
df.fillna(df.median())             # Fill with median

# Interpolate (for time series)
df['sales'].interpolate(method='linear')
df['sales'].interpolate(method='time')
```

#### B. Handling Duplicates

```python
# Detect
duplicates = df.duplicated()
print(f"Duplicates: {duplicates.sum()}")

# View Duplicates
df[df.duplicated()]

# Remove
df.drop_duplicates()
df.drop_duplicates(subset=['customer_id', 'order_date'])
df.drop_duplicates(keep='last')    # Keep last occurrence
df.drop_duplicates(keep=False)     # Remove all duplicates
```

#### C. String Operations

```python
# Basic Operations
df['product'].str.lower()
df['product'].str.upper()
df['product'].str.title()
df['product'].str.strip()
df['product'].str.replace('old', 'new')

# Contains
df[df['product'].str.contains('Laptop')]
df[df['product'].str.contains('laptop', case=False)]  # Case insensitive

# Split
df[['first_name', 'last_name']] = df['name'].str.split(' ', expand=True)

# Extract with Regex
df['year'] = df['date_str'].str.extract(r'(\d{4})')

# String Length
df['product_length'] = df['product'].str.len()

# Concatenate
df['full_name'] = df['first_name'] + ' ' + df['last_name']
```

#### D. DateTime Operations

```python
# Convert to DateTime
df['order_date'] = pd.to_datetime(df['order_date'])

# Extract Components
df['year'] = df['order_date'].dt.year
df['month'] = df['order_date'].dt.month
df['day'] = df['order_date'].dt.day
df['hour'] = df['order_date'].dt.hour
df['dayofweek'] = df['order_date'].dt.dayofweek
df['dayname'] = df['order_date'].dt.day_name()
df['quarter'] = df['order_date'].dt.quarter
df['is_weekend'] = df['order_date'].dt.dayofweek.isin([5, 6])

# Date Arithmetic
df['next_week'] = df['order_date'] + pd.Timedelta(days=7)
df['previous_month'] = df['order_date'] - pd.DateOffset(months=1)
df['days_diff'] = (df['end_date'] - df['start_date']).dt.days

# Time-based Filtering
df[df['order_date'].dt.year == 2024]
df[df['order_date'].between('2024-01-01', '2024-12-31')]

# Resampling (Time Series)
df.set_index('order_date', inplace=True)
daily = df.resample('D').sum()
weekly = df.resample('W').sum()
monthly = df.resample('M').sum()
quarterly = df.resample('Q').sum()

# Rolling Windows
df['ma_7'] = df['sales'].rolling(window=7).mean()
df['ma_30'] = df['sales'].rolling(window=30).mean()
df['rolling_sum'] = df['sales'].rolling(window=7).sum()
```

#### E. Categorical Data

```python
# Convert to Category (saves memory)
df['category'] = df['category'].astype('category')
df['region'] = df['region'].astype('category')

# Category Properties
df['category'].cat.categories
df['category'].cat.codes

# Add/Remove Categories
df['category'] = df['category'].cat.add_categories(['New Category'])
df['category'] = df['category'].cat.remove_categories(['Old Category'])

# Reorder Categories
df['size'] = pd.Categorical(df['size'], categories=['S', 'M', 'L', 'XL'], ordered=True)
```

#### 🎯 **Exercise 1.4: Advanced Pandas**

```python
"""
Advanced Data Cleaning Exercise:

1. Load a messy dataset
2. Handle missing values appropriately
3. Remove duplicates
4. Clean string columns (strip, lowercase, etc.)
5. Convert date columns and extract features
6. Create new features from existing ones
7. Export cleaned dataset
"""

# Your solutions here:
```

---

## 📊 Module 2: Statistics for Data Science {#module-2-statistics}

### **2.1 Descriptive Statistics**

#### A. Measures of Central Tendency

```python
import pandas as pd
import numpy as np
from scipy import stats

data = [10, 20, 30, 40, 50]

# Mean (Average)
mean = np.mean(data)              # 30.0
df_mean = df['column'].mean()

# Median (Middle value)
median = np.median(data)          # 30.0
df_median = df['column'].median()

# Mode (Most common)
mode = stats.mode(data)
df_mode = df['column'].mode()[0]

# When to use?
# Mean: Normal distribution, no outliers
# Median: Skewed data, with outliers
# Mode: Categorical data

# Geometric Mean (for growth rates)
from scipy.stats import gmean
geo_mean = gmean([1.1, 1.2, 1.15])  # Average growth rate

# Harmonic Mean (for rates)
from scipy.stats import hmean
harm_mean = hmean([30, 40, 60])     # Average speed
```

#### B. Measures of Dispersion

```python
# Range
range_val = max(data) - min(data)
df_range = df['column'].max() - df['column'].min()

# Variance
variance = np.var(data)           # Population variance
variance = np.var(data, ddof=1)   # Sample variance
df_var = df['column'].var()

# Standard Deviation
std = np.std(data)                # Population std
std = np.std(data, ddof=1)        # Sample std
df_std = df['column'].std()

# Coefficient of Variation (CV)
cv = (std / mean) * 100           # Relative variability

# Interquartile Range (IQR)
Q1 = np.percentile(data, 25)
Q3 = np.percentile(data, 75)
IQR = Q3 - Q1

df_Q1 = df['column'].quantile(0.25)
df_Q3 = df['column'].quantile(0.75)
df_IQR = df_Q3 - df_Q1

# Mean Absolute Deviation
mad = np.mean(np.abs(data - np.mean(data)))
```

#### C. Measures of Shape

```python
# Skewness (Asymmetry)
skewness = stats.skew(data)
df_skew = df['column'].skew()

# Interpretation:
# skew = 0: Symmetric (Normal distribution)
# skew > 0: Right-skewed (tail on right)
# skew < 0: Left-skewed (tail on left)

# Kurtosis (Tailedness)
kurtosis = stats.kurtosis(data)
df_kurt = df['column'].kurtosis()

# Interpretation:
# kurt = 0: Normal distribution (mesokurtic)
# kurt > 0: Heavy tails (leptokurtic)
# kurt < 0: Light tails (platykurtic)
```

#### D. Percentiles and Quartiles

```python
# Percentiles
p10 = np.percentile(data, 10)
p25 = np.percentile(data, 25)     # Q1
p50 = np.percentile(data, 50)     # Median
p75 = np.percentile(data, 75)     # Q3
p90 = np.percentile(data, 90)
p95 = np.percentile(data, 95)
p99 = np.percentile(data, 99)

# Using Pandas
df['column'].quantile(0.25)
df['column'].quantile([0.25, 0.5, 0.75])
```

#### 🎯 **Exercise 2.1: Descriptive Statistics**

```python
"""
1. Calculate all measures of central tendency for a dataset
2. Calculate all measures of dispersion
3. Identify if the distribution is skewed
4. Find outliers using IQR method
5. Create a comprehensive statistical summary
"""

# Your solutions here:
```

---

### **2.2 Probability Distributions**

#### A. Normal Distribution

```python
from scipy import stats
import matplotlib.pyplot as plt

# Create normal distribution
mu = 100        # Mean
sigma = 15      # Standard deviation
normal_dist = stats.norm(mu, sigma)

# Generate random data
data = normal_dist.rvs(size=1000)

# PDF (Probability Density Function)
x = np.linspace(50, 150, 100)
pdf = normal_dist.pdf(x)

plt.plot(x, pdf)
plt.title('Normal Distribution PDF')
plt.show()

# CDF (Cumulative Distribution Function)
cdf = normal_dist.cdf(x)

# Calculate probabilities
prob_less_than_100 = normal_dist.cdf(100)
prob_between = normal_dist.cdf(110) - normal_dist.cdf(90)

# Z-score
z_score = (120 - mu) / sigma
prob = normal_dist.cdf(120)

# Inverse (find value for given probability)
value_at_95th = normal_dist.ppf(0.95)
```

#### B. Other Distributions

```python
# Binomial Distribution
n = 10          # Number of trials
p = 0.5         # Probability of success
binomial = stats.binom(n, p)
prob_5_successes = binomial.pmf(5)

# Poisson Distribution (events per time period)
lambda_param = 5  # Average events
poisson = stats.poisson(lambda_param)
prob_3_events = poisson.pmf(3)

# Exponential Distribution (time between events)
scale = 1/5     # 1/lambda
exponential = stats.expon(scale=scale)

# Uniform Distribution
uniform = stats.uniform(loc=0, scale=10)  # Between 0 and 10
```

#### C. Testing for Normality

```python
# Shapiro-Wilk Test
statistic, p_value = stats.shapiro(data)
if p_value > 0.05:
    print("Data is normally distributed")
else:
    print("Data is NOT normally distributed")

# Kolmogorov-Smirnov Test
statistic, p_value = stats.kstest(data, 'norm')

# Q-Q Plot (Visual test)
stats.probplot(data, dist="norm", plot=plt)
plt.show()
```

#### 🎯 **Exercise 2.2: Probability**

```python
"""
1. Generate 1000 samples from normal distribution
2. Test if they're normally distributed
3. Calculate probability of values in certain ranges
4. Create visualizations (PDF, CDF, histogram)
5. Compare different distributions
"""

# Your solutions here:
```

---

### **2.3 Hypothesis Testing**

#### A. T-Test (Compare Means)

```python
from scipy import stats

# One-Sample T-Test
# H0: population mean = hypothesized mean
# H1: population mean ≠ hypothesized mean

sample = [100, 105, 98, 103, 101, 99, 102, 104]
hypothesized_mean = 100

t_stat, p_value = stats.ttest_1samp(sample, hypothesized_mean)

print(f"T-statistic: {t_stat:.4f}")
print(f"P-value: {p_value:.4f}")

if p_value < 0.05:
    print("Reject null hypothesis")
else:
    print("Fail to reject null hypothesis")

# Two-Sample T-Test (Independent)
# H0: mean1 = mean2
# H1: mean1 ≠ mean2

group1 = [100, 105, 98, 103, 101]
group2 = [95, 92, 96, 94, 93]

t_stat, p_value = stats.ttest_ind(group1, group2)

# Paired T-Test (Before/After)
before = [100, 105, 98, 103, 101]
after = [102, 108, 101, 106, 104]

t_stat, p_value = stats.ttest_rel(before, after)
```

#### B. ANOVA (Compare Multiple Groups)

```python
# One-Way ANOVA
# H0: All group means are equal
# H1: At least one group mean is different

group1 = [10, 12, 11, 13, 12]
group2 = [15, 17, 16, 18, 16]
group3 = [20, 22, 21, 23, 22]

f_stat, p_value = stats.f_oneway(group1, group2, group3)

print(f"F-statistic: {f_stat:.4f}")
print(f"P-value: {p_value:.4f}")

if p_value < 0.05:
    print("At least one group is significantly different")
```

#### C. Chi-Square Test (Categorical Data)

```python
# Chi-Square Test of Independence
# H0: Variables are independent
# H1: Variables are dependent

# Create contingency table
data = pd.crosstab(df['category'], df['region'])

chi2, p_value, dof, expected = stats.chi2_contingency(data)

print(f"Chi-square: {chi2:.4f}")
print(f"P-value: {p_value:.4f}")
print(f"Degrees of freedom: {dof}")

if p_value < 0.05:
    print("Variables are dependent")
else:
    print("Variables are independent")
```

#### D. Correlation Tests

```python
# Pearson Correlation (Linear relationship)
corr, p_value = stats.pearsonr(df['x'], df['y'])

print(f"Correlation: {corr:.3f}")
print(f"P-value: {p_value:.4f}")

# Interpretation:
# |corr| = 0.0-0.3: Weak
# |corr| = 0.3-0.7: Moderate
# |corr| = 0.7-1.0: Strong

# Spearman Correlation (Monotonic relationship)
corr, p_value = stats.spearmanr(df['x'], df['y'])
```

#### E. A/B Testing

```python
# Z-test for Proportions
from statsmodels.stats.proportion import proportions_ztest

# Control group: 1000 visitors, 100 conversions
# Treatment group: 1000 visitors, 125 conversions

count = np.array([125, 100])
nobs = np.array([1000, 1000])

z_stat, p_value = proportions_ztest(count, nobs)

print(f"Z-statistic: {z_stat:.4f}")
print(f"P-value: {p_value:.4f}")

# Calculate conversion rates
conv_rate_control = 100 / 1000
conv_rate_treatment = 125 / 1000
lift = (conv_rate_treatment - conv_rate_control) / conv_rate_control

print(f"Control CR: {conv_rate_control:.2%}")
print(f"Treatment CR: {conv_rate_treatment:.2%}")
print(f"Lift: {lift:.2%}")

if p_value < 0.05:
    print("Statistically significant improvement!")
else:
    print("Not statistically significant")
```

#### 🎯 **Exercise 2.3: Hypothesis Testing**

```python
"""
A/B Test Scenario:
You ran an A/B test on website design:
- Version A: 5000 visitors, 250 purchases
- Version B: 5000 visitors, 300 purchases

1. Calculate conversion rates
2. Perform statistical test
3. Calculate lift
4. Determine if result is significant
5. Make a recommendation
"""

# Your solutions here:
```

---

### **2.4 Confidence Intervals**

```python
from scipy import stats

# Confidence Interval for Mean
data = [100, 105, 98, 103, 101, 99, 102, 104, 97, 106]

mean = np.mean(data)
std_err = stats.sem(data)  # Standard error
confidence = 0.95

# Calculate CI
ci = stats.t.interval(confidence, len(data)-1, loc=mean, scale=std_err)

print(f"Mean: {mean:.2f}")
print(f"95% CI: [{ci[0]:.2f}, {ci[1]:.2f}]")

# Interpretation: We are 95% confident that the true population mean
# lies between ci[0] and ci[1]
```

#### 🎯 **Exercise 2.4: Complete Statistical Analysis**

```python
"""
Complete Statistical Analysis Project:

Dataset: Customer satisfaction scores (1-10) from two stores

1. Calculate descriptive statistics for both stores
2. Test if data is normally distributed
3. Compare means using appropriate t-test
4. Calculate confidence intervals
5. Visualize distributions
6. Write a conclusion with recommendations
"""

# Your solutions here:
```

---

## 🔧 Module 3: Feature Engineering & Data Preprocessing {#module-3-feature-engineering}

### **3.1 Handling Missing Data**

#### A. Understanding Missing Data Types

```python
# MCAR: Missing Completely At Random
# MAR: Missing At Random
# MNAR: Missing Not At Random

# Detect missing data
df.isnull().sum()
df.isnull().sum() / len(df) * 100  # Percentage

# Visualize missing data
import missingno as msno
msno.matrix(df)
msno.bar(df)
msno.heatmap(df)  # Correlation of missingness
```

#### B. Missing Data Strategies

```python
# 1. Deletion
# Drop rows
df_clean = df.dropna()  # Drop any row with missing
df_clean = df.dropna(thresh=len(df.columns)-2)  # Keep if at least n-2 values

# Drop columns
df_clean = df.dropna(axis=1)  # Drop columns with any missing
missing_pct = df.isnull().sum() / len(df)
df_clean = df.loc[:, missing_pct < 0.3]  # Drop if >30% missing

# 2. Imputation - Simple
df['column'].fillna(df['column'].mean())     # Mean
df['column'].fillna(df['column'].median())   # Median
df['column'].fillna(df['column'].mode()[0])  # Mode

# 3. Imputation - Advanced
from sklearn.impute import SimpleImputer, KNNImputer

# Simple Imputer
imputer = SimpleImputer(strategy='mean')  # or 'median', 'most_frequent', 'constant'
df[['col1', 'col2']] = imputer.fit_transform(df[['col1', 'col2']])

# KNN Imputer
imputer = KNNImputer(n_neighbors=5)
df_imputed = imputer.fit_transform(df)

# 4. Forward/Backward Fill (Time Series)
df['column'].fillna(method='ffill')  # Forward fill
df['column'].fillna(method='bfill')  # Backward fill

# 5. Interpolation
df['column'].interpolate(method='linear')
df['column'].interpolate(method='polynomial', order=2)

# 6. Create "Missing" Indicator
df['column_missing'] = df['column'].isnull().astype(int)
df['column'].fillna(df['column'].median(), inplace=True)
```

#### 🎯 **Exercise 3.1: Missing Data**

```python
"""
1. Load dataset with missing values
2. Analyze pattern of missingness
3. Decide strategy for each column
4. Implement different imputation methods
5. Compare results
"""

# Your solutions here:
```

---

### **3.2 Handling Categorical Variables**

#### A. Label Encoding

```python
from sklearn.preprocessing import LabelEncoder

# Label Encoding (for ordinal data)
le = LabelEncoder()
df['size_encoded'] = le.fit_transform(df['size'])

# Manual encoding (when order matters)
size_mapping = {'S': 1, 'M': 2, 'L': 3, 'XL': 4}
df['size_encoded'] = df['size'].map(size_mapping)
```

#### B. One-Hot Encoding

```python
# One-Hot Encoding (for nominal data)
df_encoded = pd.get_dummies(df, columns=['category', 'region'])

# With prefix
df_encoded = pd.get_dummies(df, columns=['category'], prefix='cat')

# Drop first to avoid multicollinearity
df_encoded = pd.get_dummies(df, columns=['category'], drop_first=True)

# Using sklearn
from sklearn.preprocessing import OneHotEncoder

ohe = OneHotEncoder(sparse=False, drop='first')
encoded = ohe.fit_transform(df[['category']])
encoded_df = pd.DataFrame(encoded, columns=ohe.get_feature_names_out())
```

#### C. Target Encoding

```python
# Replace category with mean of target variable
category_means = df.groupby('category')['target'].mean()
df['category_encoded'] = df['category'].map(category_means)

# With smoothing (to handle rare categories)
def target_encode_smooth(df, column, target, weight=100):
    global_mean = df[target].mean()
    agg = df.groupby(column)[target].agg(['count', 'mean'])
    counts = agg['count']
    means = agg['mean']
    smooth = (counts * means + weight * global_mean) / (counts + weight)
    return df[column].map(smooth)

df['category_encoded'] = target_encode_smooth(df, 'category', 'revenue')
```

#### D. Frequency Encoding

```python
# Replace with frequency
freq = df['category'].value_counts()
df['category_freq'] = df['category'].map(freq)

# Or percentage
freq_pct = df['category'].value_counts(normalize=True)
df['category_freq_pct'] = df['category'].map(freq_pct)
```

#### 🎯 **Exercise 3.2: Encoding**

```python
"""
1. Identify categorical variables in dataset
2. Determine which encoding method for each
3. Implement different encoding techniques
4. Compare impact on model performance
"""

# Your solutions here:
```

---

### **3.3 Feature Scaling**

#### A. Standardization (Z-score Normalization)

```python
from sklearn.preprocessing import StandardScaler

# Standardization: mean=0, std=1
# x_scaled = (x - mean) / std

scaler = StandardScaler()
df[['price', 'quantity']] = scaler.fit_transform(df[['price', 'quantity']])

# Manual
df['price_scaled'] = (df['price'] - df['price'].mean()) / df['price'].std()
```

#### B. Min-Max Normalization

```python
from sklearn.preprocessing import MinMaxScaler

# Min-Max: scale to [0, 1]
# x_scaled = (x - min) / (max - min)

scaler = MinMaxScaler()
df[['price', 'quantity']] = scaler.fit_transform(df[['price', 'quantity']])

# Manual
df['price_scaled'] = (df['price'] - df['price'].min()) / (df['price'].max() - df['price'].min())

# Custom range [a, b]
scaler = MinMaxScaler(feature_range=(0, 100))
```

#### C. Robust Scaling

```python
from sklearn.preprocessing import RobustScaler

# Uses median and IQR (robust to outliers)
# x_scaled = (x - median) / IQR

scaler = RobustScaler()
df[['price', 'quantity']] = scaler.fit_transform(df[['price', 'quantity']])
```

#### D. Log Transformation

```python
# For right-skewed data
df['price_log'] = np.log(df['price'])
df['price_log1p'] = np.log1p(df['price'])  # log(1+x) for zeros

# Box-Cox Transformation
from scipy.stats import boxcox
df['price_boxcox'], lambda_param = boxcox(df['price'])
```

#### 🎯 **Exercise 3.3: Scaling**

```python
"""
1. Load dataset with different scales
2. Apply different scaling methods
3. Visualize before/after distributions
4. Compare impact on model
"""

# Your solutions here:
```

---

### **3.4 Feature Creation**

#### A. Date Features

```python
# Extract from datetime
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['dayofweek'] = df['date'].dt.dayofweek
df['quarter'] = df['date'].dt.quarter
df['is_weekend'] = df['date'].dt.dayofweek.isin([5, 6]).astype(int)
df['is_month_start'] = df['date'].dt.is_month_start.astype(int)
df['is_month_end'] = df['date'].dt.is_month_end.astype(int)

# Time since event
df['days_since_first_order'] = (df['order_date'] - df['first_order_date']).dt.days

# Cyclical encoding (for periodic features)
df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)
```

#### B. Aggregation Features

```python
# Customer-level features
customer_features = df.groupby('customer_id').agg({
    'order_id': 'count',                    # Number of orders
    'revenue': ['sum', 'mean', 'std'],      # Revenue stats
    'order_date': ['min', 'max'],           # First/last order
    'product': 'nunique'                    # Product diversity
})

# Flatten multi-level columns
customer_features.columns = ['_'.join(col).strip() for col in customer_features.columns]

# Merge back
df = df.merge(customer_features, on='customer_id', how='left')
```

#### C. Interaction Features

```python
# Mathematical operations
df['price_quantity_interaction'] = df['price'] * df['quantity']
df['price_quantity_ratio'] = df['price'] / df['quantity']

# Polynomial features
from sklearn.preprocessing import PolynomialFeatures

poly = PolynomialFeatures(degree=2, include_bias=False)
poly_features = poly.fit_transform(df[['price', 'quantity']])
```

#### D. Domain-Specific Features

```python
# E-commerce example
df['discount_percentage'] = (df['original_price'] - df['sale_price']) / df['original_price'] * 100
df['profit_margin'] = (df['price'] - df['cost']) / df['price'] * 100
df['is_discounted'] = (df['discount_percentage'] > 0).astype(int)
df['price_category'] = pd.cut(df['price'], bins=[0, 50, 200, 1000], labels=['Low', 'Medium', 'High'])

# Customer behavior
df['average_order_value'] = df.groupby('customer_id')['revenue'].transform('mean')
df['orders_per_month'] = df.groupby('customer_id')['order_id'].transform('count') / df['customer_tenure_months']
```

#### 🎯 **Exercise 3.4: Feature Engineering**

```python
"""
E-commerce Dataset Feature Engineering:

1. Create date/time features
2. Create customer aggregation features
3. Create interaction features
4. Create domain-specific features
5. Evaluate feature importance
"""

# Your solutions here:
```

---

### **3.5 Handling Outliers**

#### A. Detection Methods

```python
# 1. Z-Score Method
from scipy import stats

z_scores = np.abs(stats.zscore(df['price']))
outliers = df[z_scores > 3]

# 2. IQR Method
Q1 = df['price'].quantile(0.25)
Q3 = df['price'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df['price'] < lower_bound) | (df['price'] > upper_bound)]

# 3. Isolation Forest
from sklearn.ensemble import IsolationForest

iso = IsolationForest(contamination=0.1)
outliers = iso.fit_predict(df[['price', 'quantity']])
df['is_outlier'] = (outliers == -1)
```

#### B. Handling Outliers

```python
# 1. Remove
df_clean = df[(df['price'] >= lower_bound) & (df['price'] <= upper_bound)]

# 2. Cap (Winsorization)
df['price_capped'] = df['price'].clip(lower=lower_bound, upper=upper_bound)

# 3. Transform
df['price_log'] = np.log1p(df['price'])  # Reduces impact

# 4. Keep but flag
df['is_outlier'] = ((df['price'] < lower_bound) | (df['price'] > upper_bound)).astype(int)
```

#### 🎯 **Exercise 3.5: Complete Preprocessing Pipeline**

```python
"""
Create a complete preprocessing pipeline:

1. Handle missing values
2. Encode categorical variables
3. Scale numerical features
4. Create new features
5. Handle outliers
6. Save preprocessing steps for future use

Make it reusable with sklearn Pipeline!
"""

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

# Your solutions here:
```

---

## 🔍 Module 4: Exploratory Data Analysis (EDA) {#module-4-eda}

### **4.1 Univariate Analysis**

#### A. Numerical Variables

```python
import matplotlib.pyplot as plt
import seaborn as sns

# Summary statistics
df['price'].describe()

# Histogram
plt.figure(figsize=(10, 6))
plt.hist(df['price'], bins=30, edgecolor='black')
plt.title('Price Distribution')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()

# Seaborn histogram with KDE
sns.histplot(data=df, x='price', kde=True, bins=30)
plt.show()

# Box plot
sns.boxplot(y=df['price'])
plt.title('Price Box Plot')
plt.show()

# Violin plot (shows distribution shape)
sns.violinplot(y=df['price'])
plt.show()

# Check for normality
print(f"Skewness: {df['price'].skew():.2f}")
print(f"Kurtosis: {df['price'].kurtosis():.2f}")
```

#### B. Categorical Variables

```python
# Value counts
category_counts = df['category'].value_counts()
print(category_counts)

# Bar plot
plt.figure(figsize=(10, 6))
category_counts.plot(kind='bar', color='steelblue')
plt.title('Category Distribution')
plt.xlabel('Category')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.show()

# Pie chart
plt.figure(figsize=(8, 8))
plt.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%')
plt.title('Category Distribution')
plt.show()

# Seaborn count plot
sns.countplot(data=df, x='category', order=df['category'].value_counts().index)
plt.xticks(rotation=45)
plt.show()
```

#### 🎯 **Exercise 4.1: Univariate Analysis**

```python
"""
Perform complete univariate analysis:

1. Analyze all numerical variables
   - Summary statistics
   - Distributions (histogram, box plot)
   - Check for normality and outliers

2. Analyze all categorical variables
   - Value counts and proportions
   - Visualizations
   - Identify rare categories

3. Document findings and insights
"""

# Your solutions here:
```

---

### **4.2 Bivariate Analysis**

#### A. Numerical vs Numerical

```python
# Scatter plot
plt.figure(figsize=(10, 6))
plt.scatter(df['price'], df['quantity'], alpha=0.5)
plt.xlabel('Price')
plt.ylabel('Quantity')
plt.title('Price vs Quantity')
plt.show()

# Seaborn scatter with regression line
sns.regplot(data=df, x='price', y='quantity')
plt.show()

# Joint plot (scatter + distributions)
sns.jointplot(data=df, x='price', y='quantity', kind='reg', height=8)
plt.show()

# Correlation
corr = df['price'].corr(df['quantity'])
print(f"Correlation: {corr:.3f}")

# Hexbin plot (for large datasets)
df.plot.hexbin(x='price', y='quantity', gridsize=20)
plt.show()
```

#### B. Categorical vs Numerical

```python
# Box plots by category
plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x='category', y='price')
plt.title('Price by Category')
plt.xticks(rotation=45)
plt.show()

# Violin plots
sns.violinplot(data=df, x='category', y='price')
plt.show()

# Bar plot with error bars
df.groupby('category')['price'].mean().plot(kind='bar', 
                                             yerr=df.groupby('category')['price'].std())
plt.show()

# Strip plot (show all points)
sns.stripplot(data=df, x='category', y='price', alpha=0.5)
plt.show()

# Statistical comparison
for category in df['category'].unique():
    cat_data = df[df['category'] == category]['price']
    print(f"{category}: Mean = {cat_data.mean():.2f}, Median = {cat_data.median():.2f}")
```

#### C. Categorical vs Categorical

```python
# Cross-tabulation
crosstab = pd.crosstab(df['category'], df['region'])
print(crosstab)

# Normalized
crosstab_norm = pd.crosstab(df['category'], df['region'], normalize='index')
print(crosstab_norm)

# Heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(crosstab, annot=True, fmt='d', cmap='YlOrRd')
plt.title('Category vs Region')
plt.show()

# Stacked bar chart
crosstab.plot(kind='bar', stacked=True, figsize=(12, 6))
plt.title('Category vs Region Distribution')
plt.legend(title='Region')
plt.show()

# Chi-square test
from scipy.stats import chi2_contingency
chi2, p_value, dof, expected = chi2_contingency(crosstab)
print(f"Chi-square: {chi2:.4f}, P-value: {p_value:.4f}")
```

#### 🎯 **Exercise 4.2: Bivariate Analysis**

```python
"""
Bivariate analysis project:

1. Analyze relationships between all numerical pairs
2. Compare numerical variables across categories
3. Examine relationships between categorical variables
4. Statistical testing where appropriate
5. Document key findings
"""

# Your solutions here:
```

---

### **4.3 Multivariate Analysis**

#### A. Correlation Matrix

```python
# Calculate correlation
numeric_cols = df.select_dtypes(include=[np.number]).columns
corr_matrix = df[numeric_cols].corr()

# Heatmap
plt.figure(figsize=(12, 10))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, 
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})
plt.title('Correlation Matrix')
plt.show()

# Find highly correlated pairs
high_corr = []
for i in range(len(corr_matrix.columns)):
    for j in range(i+1, len(corr_matrix.columns)):
        if abs(corr_matrix.iloc[i, j]) > 0.7:
            high_corr.append((corr_matrix.columns[i], 
                            corr_matrix.columns[j], 
                            corr_matrix.iloc[i, j]))

print("Highly correlated pairs:")
for pair in high_corr:
    print(f"{pair[0]} - {pair[1]}: {pair[2]:.3f}")
```

#### B. Pair Plot

```python
# Pair plot (all combinations)
sns.pairplot(df[['price', 'quantity', 'revenue', 'category']], 
             hue='category', 
             diag_kind='kde')
plt.show()
```

#### C. 3D Visualization

```python
from mpl_toolkits.mplot3d import Axes3D

fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

scatter = ax.scatter(df['price'], 
                     df['quantity'], 
                     df['revenue'],
                     c=df['category'].astype('category').cat.codes,
                     cmap='viridis')

ax.set_xlabel('Price')
ax.set_ylabel('Quantity')
ax.set_zlabel('Revenue')
plt.colorbar(scatter)
plt.show()
```

#### D. Facet Grids

```python
# Create grid of plots
g = sns.FacetGrid(df, col='category', row='region', height=4)
g.map(plt.hist, 'price', bins=20)
plt.show()

# Scatter plots by category
g = sns.FacetGrid(df, col='category', height=5)
g.map(sns.scatterplot, 'price', 'quantity')
plt.show()
```

#### 🎯 **Exercise 4.3: Multivariate Analysis**

```python
"""
Comprehensive multivariate analysis:

1. Create correlation matrix
2. Identify multicollinearity issues
3. Create pair plots
4. Analyze interactions between 3+ variables
5. Use facet grids for segmented analysis
"""

# Your solutions here:
```

---

### **4.4 Time Series Analysis**

```python
# Ensure datetime index
df['order_date'] = pd.to_datetime(df['order_date'])
df = df.set_index('order_date')

# Resample to different frequencies
daily = df['revenue'].resample('D').sum()
weekly = df['revenue'].resample('W').sum()
monthly = df['revenue'].resample('M').sum()

# Plot time series
plt.figure(figsize=(14, 6))
monthly.plot()
plt.title('Monthly Revenue Trend')
plt.xlabel('Date')
plt.ylabel('Revenue')
plt.grid(True)
plt.show()

# Decomposition
from statsmodels.tsa.seasonal import seasonal_decompose

decomposition = seasonal_decompose(monthly, model='additive')

fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1, figsize=(14, 10))
decomposition.observed.plot(ax=ax1)
ax1.set_ylabel('Observed')
decomposition.trend.plot(ax=ax2)
ax2.set_ylabel('Trend')
decomposition.seasonal.plot(ax=ax3)
ax3.set_ylabel('Seasonal')
decomposition.resid.plot(ax=ax4)
ax4.set_ylabel('Residual')
plt.tight_layout()
plt.show()

# Moving averages
df['ma_7'] = df['revenue'].rolling(window=7).mean()
df['ma_30'] = df['revenue'].rolling(window=30).mean()

plt.figure(figsize=(14, 6))
plt.plot(df.index, df['revenue'], label='Daily', alpha=0.3)
plt.plot(df.index, df['ma_7'], label='7-day MA')
plt.plot(df.index, df['ma_30'], label='30-day MA')
plt.legend()
plt.title('Revenue with Moving Averages')
plt.show()
```

#### 🎯 **Exercise 4.4: Time Series EDA**

```python
"""
Time series analysis project:

1. Plot daily, weekly, monthly trends
2. Identify seasonality patterns
3. Calculate moving averages
4. Decompose time series
5. Identify anomalies and patterns
"""

# Your solutions here:
```

---

## 💾 Module 5: SQL for Data Analysts {#module-5-sql}

### **5.1 SQL Basics**

```sql
-- SELECT basics
SELECT * FROM orders;
SELECT order_id, customer_id, revenue FROM orders;
SELECT DISTINCT category FROM products;

-- WHERE clause
SELECT * FROM orders WHERE revenue > 1000;
SELECT * FROM orders WHERE category = 'Electronics';
SELECT * FROM orders WHERE order_date >= '2024-01-01';

-- Multiple conditions
SELECT * FROM orders 
WHERE revenue > 1000 AND category = 'Electronics';

SELECT * FROM orders 
WHERE category = 'Electronics' OR category = 'Accessories';

SELECT * FROM orders 
WHERE category IN ('Electronics', 'Accessories', 'Home Office');

-- LIKE operator (pattern matching)
SELECT * FROM products WHERE product_name LIKE '%Laptop%';
SELECT * FROM customers WHERE email LIKE '%@gmail.com';

-- BETWEEN
SELECT * FROM orders 
WHERE order_date BETWEEN '2024-01-01' AND '2024-12-31';

-- NULL values
SELECT * FROM orders WHERE discount IS NULL;
SELECT * FROM orders WHERE discount IS NOT NULL;

-- ORDER BY
SELECT * FROM orders ORDER BY revenue DESC;
SELECT * FROM orders ORDER BY category ASC, revenue DESC;

-- LIMIT
SELECT * FROM orders ORDER BY revenue DESC LIMIT 10;
```

---

### **5.2 Aggregate Functions**

```sql
-- Basic aggregations
SELECT COUNT(*) FROM orders;
SELECT COUNT(DISTINCT customer_id) FROM orders;
SELECT SUM(revenue) AS total_revenue FROM orders;
SELECT AVG(revenue) AS average_revenue FROM orders;
SELECT MIN(revenue) AS min_revenue FROM orders;
SELECT MAX(revenue) AS max_revenue FROM orders;

-- GROUP BY
SELECT 
    category,
    COUNT(*) AS num_orders,
    SUM(revenue) AS total_revenue,
    AVG(revenue) AS avg_revenue
FROM orders
GROUP BY category;

-- Multiple grouping columns
SELECT 
    category,
    region,
    SUM(revenue) AS total_revenue
FROM orders
GROUP BY category, region
ORDER BY total_revenue DESC;

-- HAVING (filter after grouping)
SELECT 
    category,
    SUM(revenue) AS total_revenue
FROM orders
GROUP BY category
HAVING SUM(revenue) > 10000;

-- Complex aggregation
SELECT 
    customer_id,
    COUNT(DISTINCT order_id) AS num_orders,
    SUM(revenue) AS total_spent,
    AVG(revenue) AS avg_order_value,
    MIN(order_date) AS first_order,
    MAX(order_date) AS last_order
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 5
ORDER BY total_spent DESC;
```

---

### **5.3 JOINs**

```sql
-- INNER JOIN
SELECT 
    o.order_id,
    o.order_date,
    c.customer_name,
    p.product_name,
    o.quantity,
    o.revenue
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN products p ON o.product_id = p.product_id;

-- LEFT JOIN
SELECT 
    c.customer_name,
    COUNT(o.order_id) AS num_orders,
    COALESCE(SUM(o.revenue), 0) AS total_spent
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_name;

-- RIGHT JOIN
SELECT 
    p.product_name,
    COUNT(o.order_id) AS times_ordered
FROM orders o
RIGHT JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name;

-- FULL OUTER JOIN
SELECT *
FROM table1
FULL OUTER JOIN table2 ON table1.id = table2.id;

-- SELF JOIN (compare rows within same table)
SELECT 
    e1.employee_name AS employee,
    e2.employee_name AS manager
FROM employees e1
LEFT JOIN employees e2 ON e1.manager_id = e2.employee_id;

-- Multiple JOINs
SELECT 
    o.order_id,
    c.customer_name,
    c.segment,
    p.product_name,
    p.category,
    o.quantity,
    o.revenue,
    o.revenue - (o.quantity * p.cost) AS profit
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN products p ON o.product_id = p.product_id
WHERE o.order_date >= '2024-01-01';
```

---

### **5.4 Subqueries**

```sql
-- Subquery in WHERE
SELECT *
FROM orders
WHERE customer_id IN (
    SELECT customer_id 
    FROM customers 
    WHERE segment = 'VIP'
);

-- Subquery in SELECT
SELECT 
    product_name,
    price,
    (SELECT AVG(price) FROM products) AS avg_price,
    price - (SELECT AVG(price) FROM products) AS price_diff
FROM products;

-- Subquery in FROM
SELECT 
    category,
    AVG(category_revenue) AS avg_category_revenue
FROM (
    SELECT 
        category,
        customer_id,
        SUM(revenue) AS category_revenue
    FROM orders
    GROUP BY category, customer_id
) AS subquery
GROUP BY category;

-- Correlated subquery
SELECT 
    o1.order_id,
    o1.revenue,
    (SELECT AVG(revenue) 
     FROM orders o2 
     WHERE o2.customer_id = o1.customer_id) AS customer_avg_revenue
FROM orders o1;
```

---

### **5.5 Window Functions**

```sql
-- ROW_NUMBER (assign unique row numbers)
SELECT 
    customer_id,
    order_date,
    revenue,
    ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS order_sequence
FROM orders;

-- RANK (with gaps for ties)
SELECT 
    product_name,
    category,
    revenue,
    RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS revenue_rank
FROM orders;

-- DENSE_RANK (no gaps for ties)
SELECT 
    product_name,
    revenue,
    DENSE_RANK() OVER (ORDER BY revenue DESC) AS revenue_rank
FROM orders;

-- Running totals (cumulative sum)
SELECT 
    order_date,
    revenue,
    SUM(revenue) OVER (ORDER BY order_date) AS running_total
FROM orders;

-- Moving averages
SELECT 
    order_date,
    revenue,
    AVG(revenue) OVER (
        ORDER BY order_date 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS ma_7_days
FROM orders;

-- LAG and LEAD (previous/next values)
SELECT 
    order_date,
    revenue,
    LAG(revenue, 1) OVER (ORDER BY order_date) AS prev_day_revenue,
    LEAD(revenue, 1) OVER (ORDER BY order_date) AS next_day_revenue,
    revenue - LAG(revenue, 1) OVER (ORDER BY order_date) AS day_over_day_change
FROM daily_revenue;

-- FIRST_VALUE and LAST_VALUE
SELECT 
    order_date,
    revenue,
    FIRST_VALUE(revenue) OVER (ORDER BY order_date) AS first_day_revenue,
    revenue / FIRST_VALUE(revenue) OVER (ORDER BY order_date) AS growth_index
FROM daily_revenue;
```

---

### **5.6 Date Functions**

```sql
-- Extract date parts
SELECT 
    order_date,
    EXTRACT(YEAR FROM order_date) AS year,
    EXTRACT(MONTH FROM order_date) AS month,
    EXTRACT(DAY FROM order_date) AS day,
    EXTRACT(DOW FROM order_date) AS day_of_week
FROM orders;

-- Date arithmetic
SELECT 
    order_date,
    order_date + INTERVAL '7 days' AS next_week,
    order_date - INTERVAL '1 month' AS previous_month,
    AGE(CURRENT_DATE, order_date) AS days_since_order
FROM orders;

-- Date truncation
SELECT 
    DATE_TRUNC('month', order_date) AS month,
    SUM(revenue) AS monthly_revenue
FROM orders
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY month;

-- Format dates
SELECT 
    order_date,
    TO_CHAR(order_date, 'YYYY-MM-DD') AS formatted_date,
    TO_CHAR(order_date, 'Month DD, YYYY') AS formatted_date_long
FROM orders;
```

---

### **5.7 Common Table Expressions (CTEs)**

```sql
-- Simple CTE
WITH monthly_revenue AS (
    SELECT 
        DATE_TRUNC('month', order_date) AS month,
        SUM(revenue) AS total_revenue
    FROM orders
    GROUP BY month
)
SELECT 
    month,
    total_revenue,
    LAG(total_revenue) OVER (ORDER BY month) AS prev_month_revenue,
    (total_revenue - LAG(total_revenue) OVER (ORDER BY month)) / 
        LAG(total_revenue) OVER (ORDER BY month) * 100 AS growth_pct
FROM monthly_revenue;

-- Multiple CTEs
WITH 
customer_stats AS (
    SELECT 
        customer_id,
        COUNT(*) AS num_orders,
        SUM(revenue) AS total_spent
    FROM orders
    GROUP BY customer_id
),
customer_segments AS (
    SELECT 
        customer_id,
        num_orders,
        total_spent,
        CASE 
            WHEN total_spent > 10000 THEN 'VIP'
            WHEN total_spent > 5000 THEN 'Premium'
            ELSE 'Regular'
        END AS segment
    FROM customer_stats
)
SELECT 
    segment,
    COUNT(*) AS num_customers,
    AVG(total_spent) AS avg_spent
FROM customer_segments
GROUP BY segment;

-- Recursive CTE (hierarchy)
WITH RECURSIVE employee_hierarchy AS (
    -- Anchor member
    SELECT employee_id, employee_name, manager_id, 1 AS level
    FROM employees
    WHERE manager_id IS NULL
    
    UNION ALL
    
    -- Recursive member
    SELECT e.employee_id, e.employee_name, e.manager_id, eh.level + 1
    FROM employees e
    INNER JOIN employee_hierarchy eh ON e.manager_id = eh.employee_id
)
SELECT * FROM employee_hierarchy;
```

---

### **5.8 CASE Statements**

```sql
-- Simple CASE
SELECT 
    product_name,
    price,
    CASE 
        WHEN price > 1000 THEN 'Expensive'
        WHEN price > 500 THEN 'Medium'
        ELSE 'Cheap'
    END AS price_category
FROM products;

-- Complex CASE with aggregation
SELECT 
    category,
    SUM(CASE WHEN region = 'North' THEN revenue ELSE 0 END) AS north_revenue,
    SUM(CASE WHEN region = 'South' THEN revenue ELSE 0 END) AS south_revenue,
    SUM(CASE WHEN region = 'East' THEN revenue ELSE 0 END) AS east_revenue,
    SUM(CASE WHEN region = 'West' THEN revenue ELSE 0 END) AS west_revenue
FROM orders
GROUP BY category;
```

---

### **5.9 Data Analysis Queries**

```sql
-- Top 10 customers by revenue
SELECT 
    c.customer_name,
    COUNT(o.order_id) AS num_orders,
    SUM(o.revenue) AS total_revenue,
    AVG(o.revenue) AS avg_order_value
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_name
ORDER BY total_revenue DESC
LIMIT 10;

-- Product performance analysis
SELECT 
    p.product_name,
    p.category,
    COUNT(o.order_id) AS times_ordered,
    SUM(o.quantity) AS total_units_sold,
    SUM(o.revenue) AS total_revenue,
    SUM(o.revenue) - SUM(o.quantity * p.cost) AS total_profit,
    (SUM(o.revenue) - SUM(o.quantity * p.cost)) / SUM(o.revenue) * 100 AS profit_margin_pct
FROM products p
INNER JOIN orders o ON p.product_id = o.product_id
GROUP BY p.product_name, p.category
ORDER BY total_revenue DESC;

-- Cohort analysis
WITH first_purchase AS (
    SELECT 
        customer_id,
        DATE_TRUNC('month', MIN(order_date)) AS cohort_month
    FROM orders
    GROUP BY customer_id
)
SELECT 
    fp.cohort_month,
    DATE_TRUNC('month', o.order_date) AS order_month,
    COUNT(DISTINCT o.customer_id) AS num_customers,
    SUM(o.revenue) AS total_revenue
FROM orders o
INNER JOIN first_purchase fp ON o.customer_id = fp.customer_id
GROUP BY fp.cohort_month, DATE_TRUNC('month', o.order_date)
ORDER BY fp.cohort_month, order_month;

-- RFM analysis
WITH rfm AS (
    SELECT 
        customer_id,
        MAX(order_date) AS last_order_date,
        COUNT(*) AS frequency,
        SUM(revenue) AS monetary
    FROM orders
    GROUP BY customer_id
)
SELECT 
    customer_id,
    CURRENT_DATE - last_order_date AS recency_days,
    frequency,
    monetary,
    NTILE(5) OVER (ORDER BY CURRENT_DATE - last_order_date DESC) AS r_score,
    NTILE(5) OVER (ORDER BY frequency) AS f_score,
    NTILE(5) OVER (ORDER BY monetary) AS m_score
FROM rfm;
```

#### 🎯 **Exercise 5.1: SQL Analysis Project**

```sql
/*
Complete SQL analysis project:

1. Calculate total revenue, orders, customers
2. Find top 10 products by revenue
3. Compare revenue across regions
4. Calculate month-over-month growth
5. Identify customers who haven't ordered in 90 days
6. Create RFM segments
7. Analyze cohort retention
*/

-- Your solutions here:
```

---

## 📊 Module 6: Power BI for Visualization & Reporting {#module-6-powerbi}

### **6.1 Power BI Basics**

#### Getting Started
- Install Power BI Desktop
- Understand the interface: Report, Data, Model views
- Connect to data sources

#### Data Import
```
1. Get Data → Select source (CSV, Excel, SQL, etc.)
2. Transform Data (Power Query)
3. Load to model
```

---

### **6.2 Power Query (ETL)**

#### Common Transformations
- Remove columns
- Change data types
- Filter rows
- Replace values
- Split columns
- Merge queries (joins)
- Append queries (union)
- Group by (aggregations)
- Pivot/Unpivot columns

#### M Language Basics
```m
// Custom column
= if [Price] > 100 then "Expensive" else "Cheap"

// Conditional column
= Table.AddColumn(#"Previous Step", "Category", 
    each if [Price] > 1000 then "Premium"
    else if [Price] > 500 then "Standard"
    else "Budget")

// Date calculations
= Date.Year([OrderDate])
= Date.MonthName([OrderDate])
= Date.DayOfWeek([OrderDate])
```

---

### **6.3 Data Modeling**

#### Relationships
- One-to-Many (most common)
- Many-to-Many (use bridge tables)
- One-to-One

#### Star Schema
```
Fact Table (Orders):
- order_id
- customer_id (FK)
- product_id (FK)
- date_id (FK)
- quantity
- revenue

Dimension Tables:
- Customers (customer_id, name, segment, region)
- Products (product_id, name, category, price)
- Date (date_id, date, year, month, quarter)
```

---

### **6.4 DAX (Data Analysis Expressions)**

#### Calculated Columns

```dax
// Price Category
Price Category = 
IF(Products[Price] > 1000, "Expensive",
   IF(Products[Price] > 500, "Medium", "Cheap"))

// Profit
Profit = Orders[Revenue] - Orders[Cost]

// Full Name
Full Name = Customers[FirstName] & " " & Customers[LastName]

// Age
Age = DATEDIFF(Customers[BirthDate], TODAY(), YEAR)
```

#### Measures (Calculations)

```dax
// Total Revenue
Total Revenue = SUM(Orders[Revenue])

// Total Orders
Total Orders = COUNT(Orders[OrderID])

// Average Order Value
Average Order Value = DIVIDE([Total Revenue], [Total Orders])

// Number of Customers
Num Customers = DISTINCTCOUNT(Orders[CustomerID])

// Revenue Per Customer
Revenue Per Customer = DIVIDE([Total Revenue], [Num Customers])

// Year-over-Year Growth
YoY Growth = 
VAR CurrentYear = [Total Revenue]
VAR PreviousYear = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('Date'[Date]))
RETURN
DIVIDE(CurrentYear - PreviousYear, PreviousYear)

// Month-over-Month Growth
MoM Growth = 
VAR CurrentMonth = [Total Revenue]
VAR PreviousMonth = CALCULATE([Total Revenue], DATEADD('Date'[Date], -1, MONTH))
RETURN
DIVIDE(CurrentMonth - PreviousMonth, PreviousMonth)

// Moving Average (3 months)
3M Moving Avg = 
CALCULATE(
    [Total Revenue],
    DATESINPERIOD('Date'[Date], LASTDATE('Date'[Date]), -3, MONTH)
) / 3
```

#### Time Intelligence

```dax
// Year-to-Date
YTD Revenue = TOTALYTD([Total Revenue], 'Date'[Date])

// Quarter-to-Date
QTD Revenue = TOTALQTD([Total Revenue], 'Date'[Date])

// Month-to-Date
MTD Revenue = TOTALMTD([Total Revenue], 'Date'[Date])

// Previous Year
PY Revenue = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('Date'[Date]))

// Previous Month
PM Revenue = CALCULATE([Total Revenue], DATEADD('Date'[Date], -1, MONTH))
```

#### Filter Functions

```dax
// Revenue for specific category
Electronics Revenue = 
CALCULATE([Total Revenue], Products[Category] = "Electronics")

// Revenue for multiple categories
Tech Revenue = 
CALCULATE([Total Revenue], 
    Products[Category] IN {"Electronics", "Accessories"})

// Top 10 Customers Revenue
Top 10 Revenue = 
CALCULATE([Total Revenue],
    TOPN(10, ALL(Customers), [Total Revenue], DESC))

// Remove all filters
All Revenue = CALCULATE([Total Revenue], ALL(Orders))
```

#### Advanced DAX

```dax
// Ranking
Revenue Rank = 
RANKX(ALL(Products[ProductName]), [Total Revenue],, DESC, DENSE)

// Running Total
Running Total = 
CALCULATE([Total Revenue],
    FILTER(ALL('Date'), 'Date'[Date] <= MAX('Date'[Date])))

// Percentage of Total
% of Total = 
DIVIDE([Total Revenue], 
    CALCULATE([Total Revenue], ALL(Products)))

// New vs Returning Customers
New Customers = 
CALCULATE(
    DISTINCTCOUNT(Orders[CustomerID]),
    FILTER(
        ALL(Orders),
        COUNTROWS(
            FILTER(Orders, 
                Orders[CustomerID] = EARLIER(Orders[CustomerID]) &&
                Orders[OrderDate] < EARLIER(Orders[OrderDate])
            )
        ) = 0
    )
)
```

---

### **6.5 Visualizations**

#### Chart Types

**Bar/Column Charts**
- Use for: Comparing categories
- Best practices: Sort by value, limit to top N

**Line Charts**
- Use for: Trends over time
- Best practices: Clear date axis, add markers for important points

**Scatter Plots**
- Use for: Relationships between variables
- Best practices: Add trend line, use color/size for 3rd/4th dimension

**Pie/Donut Charts**
- Use for: Composition (parts of whole)
- Best practices: Limit to 5-7 categories, sort by size

**Cards & KPIs**
- Use for: Single values, key metrics
- Best practices: Include comparison to target/previous period

**Tables & Matrix**
- Use for: Detailed data, drill-through
- Best practices: Conditional formatting, subtotals

**Maps**
- Use for: Geographic data
- Best practices: Choose appropriate map type (filled, bubble, shape)

---

### **6.6 Dashboard Design**

#### Principles

1. **Focus on User Needs**
   - Who is the audience?
   - What decisions need to be made?
   - What questions need answering?

2. **Visual Hierarchy**
   - Most important metrics at top/left
   - Use size and color to guide attention
   - Group related information

3. **Simplicity**
   - Less is more
   - Remove chart junk
   - Clear labels and titles

4. **Consistency**
   - Same colors for same categories
   - Consistent formatting
   - Aligned elements

5. **Interactivity**
   - Slicers for filtering
   - Drill-through for details
   - Tooltips for context

#### Dashboard Examples

**Executive Dashboard**
```
+-----------------------------------+
| KPI Cards (Revenue, Orders, etc.) |
+-----------------------------------+
| Revenue Trend (Line Chart)        |
+-----------------------------------+
| Revenue by Category (Bar Chart)   |
| Revenue by Region (Map)           |
+-----------------------------------+
```

**Sales Analysis Dashboard**
```
+-----------------------------------+
| Filters: Date, Region, Category   |
+-----------------------------------+
| Monthly Trend | Top Products      |
+-----------------------------------+
| Regional Performance (Map)        |
+-----------------------------------+
| Product Performance (Table)       |
+-----------------------------------+
```

---

### **6.7 Best Practices**

#### Performance Optimization
- Import vs DirectQuery
- Reduce column count
- Optimize DAX (avoid calculated columns when possible)
- Use aggregations
- Remove unused tables/columns

#### Report Design
- Mobile layout
- Consistent theme
- Bookmarks for navigation
- Tooltips for additional info
- Export to PDF capability

---

## 📊 Module 7: Tableau for Data Visualization {#module-7-tableau}

### **7.1 Introduction to Tableau**

#### What is Tableau?
Tableau is a powerful business intelligence and data visualization tool that helps users see and understand data through interactive dashboards and visualizations.

#### Tableau Products
- **Tableau Desktop**: Desktop application for creating visualizations
- **Tableau Server**: Enterprise platform for sharing dashboards
- **Tableau Online**: Cloud-based version of Tableau Server
- **Tableau Public**: Free version for public sharing
- **Tableau Prep**: Data preparation tool

#### Why Tableau?
- ✅ Drag-and-drop interface (no coding required)
- ✅ Real-time data connections
- ✅ Interactive dashboards
- ✅ Powerful analytics capabilities
- ✅ Large community and resources
- ✅ Integration with many data sources

---

### **7.2 Getting Started with Tableau**

#### Installation
1. Download Tableau Desktop (free 14-day trial)
2. Or use Tableau Public (free forever)
3. Install and activate with license

#### Connecting to Data

**Supported Data Sources:**
- Excel, CSV, JSON
- SQL databases (MySQL, PostgreSQL, SQL Server)
- Cloud platforms (Google BigQuery, Snowflake, AWS)
- Web data connectors
- Spatial files (Shapefiles, KML)

**Connection Types:**
- **Live Connection**: Queries database in real-time
- **Extract (.hyper)**: Creates local copy for faster performance

**Connecting Example:**
```
1. Open Tableau Desktop
2. Click "Connect" → Select data source (e.g., Excel)
3. Browse and select file
4. Preview data in Data Source tab
5. Drag tables to canvas
6. Go to Worksheet to start visualizing
```

---

### **7.3 Tableau Interface**

#### Main Components

**1. Data Pane**
- Dimensions (categorical data - blue)
- Measures (numerical data - green)
- Sets, Parameters, Calculated Fields

**2. Worksheet**
- Columns shelf
- Rows shelf
- Marks card (Color, Size, Label, Detail, Tooltip)
- Filters shelf
- Pages shelf

**3. Show Me Panel**
- Suggests appropriate chart types based on selected fields

**4. Cards and Shelves**
- **Columns**: Horizontal axis
- **Rows**: Vertical axis
- **Filters**: Filter data
- **Pages**: Create animations
- **Marks**: Customize visual properties

---

### **7.4 Creating Basic Visualizations**

#### A. Bar Chart

```
Steps:
1. Drag Category to Columns
2. Drag Sales to Rows
3. Tableau automatically creates bar chart
4. Sort by clicking sort icon
5. Add color: Drag Category to Color mark
```

**Best Practices:**
- Sort by value for easy comparison
- Use horizontal bars for long category names
- Limit to top N categories
- Add data labels for clarity

#### B. Line Chart

```
Steps:
1. Drag Order Date to Columns
2. Drag Sales to Rows
3. Tableau creates line chart
4. Right-click date → select continuous
5. Add trend line: Analytics pane → Trend Line
```

**Time Granularity:**
- Year, Quarter, Month, Week, Day
- Right-click date field to change

#### C. Scatter Plot

```
Steps:
1. Drag Profit to Columns
2. Drag Sales to Rows
3. Drag Category to Color
4. Drag Customer Name to Detail (shows all points)
5. Add trend line from Analytics pane
```

**Enhancements:**
- Size by Quantity
- Color by Category
- Add reference lines
- Show clusters

#### D. Pie Chart

```
Steps:
1. Drag Category to Columns
2. Drag Sales to Rows
3. Click "Show Me" → Select Pie Chart
4. Drag Category to Color
5. Add labels: Right-click on pie → Mark Label → Show Mark Labels
```

**When to Use:**
- Show parts of a whole
- Limited categories (5-7 max)
- When exact values aren't critical

#### E. Treemap

```
Steps:
1. Drag Category to Columns
2. Drag Sales to Rows
3. Click "Show Me" → Select Treemap
4. Drag Sub-Category to Detail
5. Drag Sales to Color for heatmap effect
```

#### F. Maps

```
Geographic Data Types:
- City, State, Country
- ZIP Code, Latitude/Longitude
- Custom Territories

Steps:
1. Double-click on State (Tableau detects geography)
2. Drag Sales to Color
3. Drag Sales to Size for bubble map
4. Adjust map style: Map → Background Maps
```

**Map Types:**
- Symbol maps (points)
- Filled maps (regions)
- Density maps (heatmaps)

---

### **7.5 Calculated Fields**

#### A. Basic Calculations

```tableau
// Profit Margin
[Profit] / [Sales]

// Profit Margin %
([Profit] / [Sales]) * 100

// Discount Amount
[Sales] * [Discount]

// Total Cost
[Sales] - [Profit]

// Average Order Value
SUM([Sales]) / COUNTD([Order ID])
```

#### B. String Functions

```tableau
// Full Name
[First Name] + " " + [Last Name]

// Extract Year from Date
YEAR([Order Date])

// First Letter
LEFT([Product Name], 1)

// Uppercase
UPPER([Customer Name])

// Replace
REPLACE([Product Name], "Old", "New")

// Contains
IF CONTAINS([Product Name], "Laptop") THEN "Contains Laptop" ELSE "Other" END
```

#### C. Date Functions

```tableau
// Current Date
TODAY()

// Date Difference (in days)
DATEDIFF('day', [Order Date], [Ship Date])

// Year
YEAR([Order Date])

// Month Name
DATENAME('month', [Order Date])

// Quarter
DATEPART('quarter', [Order Date])

// First Day of Month
DATETRUNC('month', [Order Date])

// Add Days
DATEADD('day', 7, [Order Date])
```

#### D. Logical Functions

```tableau
// IF Statement
IF [Sales] > 1000 THEN "High"
ELSEIF [Sales] > 500 THEN "Medium"
ELSE "Low"
END

// CASE Statement
CASE [Region]
    WHEN "East" THEN "Eastern"
    WHEN "West" THEN "Western"
    ELSE "Other"
END

// IIF (Immediate IF)
IIF([Profit] > 0, "Profit", "Loss")

// IS NULL
IF ISNULL([Discount]) THEN 0 ELSE [Discount] END

// ZN (Zero if Null)
ZN([Discount])
```

#### E. Aggregate Functions

```tableau
// Sum
SUM([Sales])

// Average
AVG([Sales])

// Count
COUNT([Order ID])

// Count Distinct
COUNTD([Customer ID])

// Min/Max
MIN([Order Date])
MAX([Sales])

// Median
MEDIAN([Profit])

// Percentile
PERCENTILE([Sales], 0.95)

// Standard Deviation
STDEV([Sales])

// Variance
VAR([Sales])
```

#### F. Table Calculations

```tableau
// Running Total
RUNNING_SUM(SUM([Sales]))

// Percent of Total
SUM([Sales]) / TOTAL(SUM([Sales]))

// Difference from Previous
SUM([Sales]) - LOOKUP(SUM([Sales]), -1)

// Percent Change
(SUM([Sales]) - LOOKUP(SUM([Sales]), -1)) / LOOKUP(SUM([Sales]), -1)

// Moving Average (3 months)
WINDOW_AVG(SUM([Sales]), -2, 0)

// Rank
RANK(SUM([Sales]))

// Percentile
PERCENTILE(SUM([Sales]))
```

#### G. LOD (Level of Detail) Expressions

```tableau
// Fixed LOD - Customer Total Sales
{ FIXED [Customer ID] : SUM([Sales]) }

// Include LOD - Average Sales per Customer in Category
{ INCLUDE [Customer ID] : SUM([Sales]) }

// Exclude LOD - Total Sales excluding Region
{ EXCLUDE [Region] : SUM([Sales]) }

// Example: Customer Lifetime Value
{ FIXED [Customer ID] : 
    SUM([Sales]) * AVG([Profit] / [Sales]) * COUNT([Order ID])
}

// Example: Cohort Analysis
{ FIXED [Customer ID] : MIN([Order Date]) }
```

---

### **7.6 Filters in Tableau**

#### Types of Filters

**1. Dimension Filters**
```
- Drag dimension to Filters shelf
- Select values to include/exclude
- Wildcard matching
- Condition-based filtering
- Top N filtering
```

**2. Measure Filters**
```
- Drag measure to Filters shelf
- Set range (min/max)
- At least / At most
- Special values (Null, Non-null)
```

**3. Date Filters**
```
- Relative dates (Last 7 days, This month, YTD)
- Date range
- Specific dates
- Date parts (Month, Quarter)
```

**4. Context Filters**
```
- Right-click filter → Add to Context
- Creates temporary table
- Other filters applied after context filter
- Improves performance
```

**5. Data Source Filters**
```
- Data menu → Data Source → Filters
- Applied before data loads
- Reduces data volume
- Good for large datasets
```

#### Filter Order of Operations

```
1. Extract Filters
2. Data Source Filters
3. Context Filters
4. Dimension Filters
5. Measure Filters
6. Table Calculation Filters
```

#### Interactive Filters

```
Show Filter Options:
- Single Value (List)
- Single Value (Dropdown)
- Multiple Values (List)
- Multiple Values (Dropdown)
- Multiple Values (Custom List)
- Wildcard Match
- Slider
- Relative Date
```

---

### **7.7 Parameters**

#### What are Parameters?
Parameters are dynamic values that can be used in calculations, filters, and reference lines.

#### Creating Parameters

```
Steps:
1. Right-click in Data pane → Create Parameter
2. Name: "Sales Threshold"
3. Data type: Integer
4. Current value: 1000
5. Allowable values: Range (0 to 10000)
6. Display format: Decimal
```

#### Using Parameters

**Example 1: Dynamic Filtering**
```tableau
// Create parameter "Category Filter"
// Allowable values: Electronics, Accessories, All

// Create calculated field
IF [Category Parameter] = "All" 
   OR [Category] = [Category Parameter]
THEN [Sales]
END

// Show parameter control
Right-click parameter → Show Parameter
```

**Example 2: Dynamic Measures**
```tableau
// Parameter: "Select Measure"
// Values: Sales, Profit, Quantity

// Calculated field: "Dynamic Measure"
CASE [Select Measure]
    WHEN "Sales" THEN SUM([Sales])
    WHEN "Profit" THEN SUM([Profit])
    WHEN "Quantity" THEN SUM([Quantity])
END
```

**Example 3: Top N Filter**
```tableau
// Parameter: "Top N" (Integer, 5-20)

// Calculated field: "Top N Customers"
INDEX() <= [Top N Parameter]

// Add to Filters → True
```

**Example 4: Date Range**
```tableau
// Parameters: "Start Date" and "End Date"

// Calculated field
[Order Date] >= [Start Date] AND [Order Date] <= [End Date]
```

---

### **7.8 Dashboards**

#### Creating a Dashboard

```
Steps:
1. Click "New Dashboard" button (or press Ctrl+D)
2. Set size: Fixed, Automatic, or Range
3. Drag sheets from left panel to canvas
4. Add filters, parameters, text, images
5. Arrange and format
```

#### Dashboard Objects

**1. Sheets**
- Individual visualizations
- Drag from left panel

**2. Horizontal/Vertical Containers**
- Organize multiple objects
- Control layout

**3. Text**
- Titles, descriptions, insights
- Dynamic text using fields

**4. Images**
- Logos, icons, graphics
- Can be hyperlinked

**5. Web Page**
- Embed external web content
- Can be filtered by dashboard actions

**6. Blank**
- Spacer for layout

**7. Navigation**
- Buttons to navigate between dashboards

**8. Extension**
- Third-party integrations
- Custom visualizations

#### Dashboard Actions

**1. Filter Actions**
```
Dashboard → Actions → Add Action → Filter
- Source: Dashboard or specific sheet
- Target: Sheets to filter
- Run on: Select, Hover, Menu
- Clearing: Show all values / Exclude all values
```

**2. Highlight Actions**
```
Dashboard → Actions → Add Action → Highlight
- Highlights related marks across sheets
- Useful for showing relationships
```

**3. URL Actions**
```
Dashboard → Actions → Add Action → Go to URL
- Open websites based on data
- Example: Open customer profile page
- Use <Field> placeholder for dynamic URLs
```

**4. Go to Sheet Actions**
```
Dashboard → Actions → Add Action → Go to Sheet
- Navigate to another sheet/dashboard
- Pass filter values
```

**5. Change Parameter Actions**
```
Dashboard → Actions → Add Action → Change Parameter
- Update parameter value on selection
- Useful for drill-through
```

**6. Change Set Actions**
```
Dashboard → Actions → Add Action → Change Set Values
- Add/remove values from set
- Interactive selection
```

#### Dashboard Best Practices

**Layout:**
- Most important viz at top-left
- Follow F-pattern or Z-pattern
- Use white space
- Align objects

**Performance:**
- Limit number of marks
- Use extracts instead of live connections
- Filter unnecessary data
- Reduce number of dashboards per workbook

**Interactivity:**
- Add clear instructions
- Use tooltips effectively
- Implement filter actions
- Test user flow

**Design:**
- Consistent colors
- Clear titles
- Remove chart junk
- Mobile-friendly layout

---

### **7.9 Advanced Analytics**

#### A. Reference Lines

```
Add Reference Line:
1. Right-click on axis → Add Reference Line
2. Choose scope: Entire Table, Per Pane, Per Cell
3. Select value: Average, Median, Constant, etc.
4. Customize label and formatting
```

**Types:**
- **Line**: Single value (average, median)
- **Band**: Range between two values
- **Distribution**: Show percentiles or standard deviation
- **Box Plot**: Show quartiles

#### B. Trend Lines

```
Add Trend Line:
1. Analytics pane → Trend Line
2. Drag to view
3. Right-click trend line → Edit
4. Choose model: Linear, Logarithmic, Exponential, Power, Polynomial
5. Show R-squared, p-value
```

#### C. Forecasting

```
Add Forecast:
1. Analytics pane → Forecast
2. Drag to view
3. Right-click → Forecast Options
4. Set: Forecast length, source data length
5. Ignore last: For incomplete periods
6. Show prediction intervals
```

**Requirements:**
- At least 5 data points
- Time-based dimension
- Aggregated measure

#### D. Clusters

```
Add Clusters:
1. Analytics pane → Cluster
2. Drag to scatter plot or map
3. Tableau automatically finds optimal clusters
4. Edit: Set number of clusters, variables
5. View: Which fields influence clustering
```

#### E. Statistical Summary

```
View Statistics:
1. Worksheet menu → Analysis → View Data
2. Click "Full Data" tab
3. Statistics button shows:
   - Count, Sum, Average
   - Min, Max, Median
   - Standard Deviation
```

---

### **7.10 Tableau Calculations - Advanced**

#### A. Rank Calculations

```tableau
// Basic Rank
RANK(SUM([Sales]))

// Rank within Category
RANK(SUM([Sales]), 'asc')

// Rank with tie handling
RANK_UNIQUE(SUM([Sales]))
RANK_DENSE(SUM([Sales]))
RANK_MODIFIED(SUM([Sales]))

// Top N Filter
INDEX() <= 10
```

#### B. Window Calculations

```tableau
// First Value in Window
FIRST()

// Last Value in Window
LAST()

// Size of Window
SIZE()

// Lookup Relative Position
LOOKUP(SUM([Sales]), -1)  // Previous
LOOKUP(SUM([Sales]), 1)   // Next

// Lookup by Position
FIRST_VALUE(SUM([Sales]))
LAST_VALUE(SUM([Sales]))
```

#### C. Year-over-Year Comparisons

```tableau
// Prior Year Sales
LOOKUP(ZN(SUM([Sales])), -12)  // For monthly data

// YoY Growth
(ZN(SUM([Sales])) - LOOKUP(ZN(SUM([Sales])), -12)) 
/ LOOKUP(ZN(SUM([Sales])), -12)

// YoY Difference
ZN(SUM([Sales])) - LOOKUP(ZN(SUM([Sales])), -12)
```

#### D. Cohort Analysis

```tableau
// Cohort Month (First Purchase)
{ FIXED [Customer ID] : MIN([Order Date]) }

// Cohort Age (Months since first purchase)
DATEDIFF('month', 
    { FIXED [Customer ID] : MIN([Order Date]) },
    [Order Date]
)

// Retention Rate
COUNTD([Customer ID]) / 
TOTAL(COUNTD([Customer ID])) * 100
```

#### E. Customer Lifetime Value

```tableau
// Total Orders per Customer
{ FIXED [Customer ID] : COUNTD([Order ID]) }

// Average Order Value per Customer
{ FIXED [Customer ID] : SUM([Sales]) / COUNTD([Order ID]) }

// Customer Lifetime Value
{ FIXED [Customer ID] : SUM([Sales]) }

// Profit per Customer
{ FIXED [Customer ID] : SUM([Profit]) }
```

---

### **7.11 Tableau Sets**

#### What are Sets?
Sets are custom fields that define a subset of data based on conditions.

#### Types of Sets

**1. Constant Set**
```
Create:
1. Right-click dimension → Create → Set
2. Select values manually
3. Name the set

Use:
- Highlight specific customers
- Compare set vs rest
```

**2. Computed Set**
```
Create:
1. Right-click dimension → Create → Set
2. Go to "Condition" tab
3. Set condition: By field, Top/Bottom N, Formula
4. Or use "Top" tab for Top N

Example: Top 10 Customers by Sales
- Condition: Top 10 by SUM([Sales])
```

**3. Combined Sets**
```
Create:
1. Right-click set → Create Combined Set
2. Choose operation:
   - All members in both (Intersection)
   - All members from both (Union)
   - All members in Set 1 but not in Set 2 (Difference)
```

#### Using Sets

```tableau
// In/Out of Set
- Drag set to Filters/Color
- Shows "In" vs "Out"

// Set Actions
- Create dashboard action to add/remove values
- Interactive selection

// Calculated Field with Set
IF [Customer Set] THEN "VIP" ELSE "Regular" END
```

---

### **7.12 Tableau Stories**

#### What are Stories?
Stories are sequences of visualizations that work together to tell a narrative.

#### Creating Stories

```
Steps:
1. Click "New Story" button
2. Drag sheets/dashboards to story canvas
3. Add caption for each story point
4. Add narrative text
5. Navigate using navigation buttons
```

#### Story Best Practices

**Structure:**
1. **Introduction**: Context and objectives
2. **Situation**: Current state, problem
3. **Analysis**: Detailed findings
4. **Insights**: Key discoveries
5. **Action**: Recommendations

**Tips:**
- One main point per story point
- Use captions effectively
- Consistent formatting
- Guide viewer's attention
- Test with audience

---

### **7.13 Performance Optimization**

#### A. Extracts vs Live Connection

**Extract (.hyper)**
- Faster performance
- Scheduled refreshes
- Aggregated data
- Reduced load on source

**Live Connection**
- Real-time data
- Large datasets
- No refresh needed
- Direct query

#### B. Optimization Techniques

**1. Reduce Marks**
```
- Filter unnecessary data
- Aggregate data
- Limit to top N
- Use data sampling
```

**2. Optimize Calculations**
```
- Use table calculations instead of row-level
- Move calculations to database
- Use Tableau Prep for complex transformations
- Avoid string calculations if possible
```

**3. Use Filters Efficiently**
```
- Data source filters first
- Context filters for base filtering
- Dimension filters over measure filters
- Limit filter options
```

**4. Dashboard Optimization**
```
- Limit sheets per dashboard (5-8 max)
- Use fixed size instead of automatic
- Hide unnecessary sheets
- Minimize number of data sources
```

**5. Performance Recording**
```
Help → Settings and Performance → Start Performance Recording
- Perform actions
- Stop recording
- View performance workbook
- Identify bottlenecks
```

---

### **7.14 Tableau vs Power BI Comparison**

| Feature | Tableau | Power BI |
|---------|---------|----------|
| **Ease of Use** | Intuitive drag-and-drop | Requires some learning |
| **Visualization** | ⭐⭐⭐⭐⭐ Best-in-class | ⭐⭐⭐⭐ Very good |
| **Pricing** | $$ More expensive | $ More affordable |
| **Data Modeling** | Basic | ⭐⭐⭐⭐⭐ Advanced (DAX) |
| **Community** | Large, active | Growing rapidly |
| **Learning Curve** | Easy to medium | Medium |
| **Enterprise** | Excellent | Excellent |
| **Cloud** | Tableau Online | Power BI Service |
| **Mobile** | Good | Very good |
| **R/Python** | Integrated | Integrated |
| **Best For** | Visualization focus | Microsoft ecosystem |

**When to Use Tableau:**
- Priority on visualization quality
- Non-technical users
- Need for quick insights
- Budget available

**When to Use Power BI:**
- Microsoft 365 environment
- Complex data modeling needed
- Budget constraints
- DAX expertise available

---

### **7.15 Tableau Tips & Tricks**

#### Keyboard Shortcuts

```
Navigation:
Ctrl + N: New workbook
Ctrl + O: Open workbook
Ctrl + S: Save
Ctrl + W: Close worksheet
Ctrl + D: New dashboard

View:
F7: Show/hide presentation mode
Ctrl + H: Hide/show cards

Formatting:
Ctrl + Shift + B: Bold
Ctrl + E: Clear sheet
Ctrl + A: Select all

Quick Actions:
Double-click: Add field to view
Ctrl + Drag: Copy field
Alt + Drag: Duplicate worksheet
```

#### Pro Tips

**1. Dynamic Titles**
```
- Double-click title
- Insert → [Field Name]
- Example: "Sales by <Parameters.Category>"
```

**2. Custom Color Palettes**
```
- Create .tps file in My Tableau Repository/Preferences
- XML format with color codes
```

**3. Dual Axis**
```
- Drag measure to row
- Drag second measure to row
- Right-click second measure → Dual Axis
- Right-click axis → Synchronize Axis (if needed)
```

**4. Blending Data**
```
- Connect to first data source
- Data → New Data Source
- Tableau auto-blends on common fields
- Edit relationships if needed
```

**5. Export to PowerPoint/PDF**
```
- Dashboard → Export → PowerPoint
- Includes all story points
- Can schedule via Tableau Server
```

---

### **7.16 Real-World Tableau Projects**

#### Project 1: Sales Dashboard

**Requirements:**
- KPI cards (Sales, Profit, Orders)
- Sales trend by month
- Sales by region (map)
- Top 10 products
- Category performance
- Filters: Date range, Region, Category

**Advanced Features:**
- Parameter for metric selection
- Forecast for next quarter
- YoY comparison
- Drill-through to details

---

#### Project 2: Customer Analytics

**Requirements:**
- Customer segmentation (RFM)
- Cohort retention analysis
- Customer lifetime value
- Churn prediction indicators
- Geographic distribution

**Advanced Features:**
- LOD calculations for customer metrics
- Set actions for interactive filtering
- Story presentation of findings

---

#### Project 3: Supply Chain Dashboard

**Requirements:**
- Inventory levels by product
- Lead time analysis
- Supplier performance
- Order fulfillment rates
- Cost analysis

**Advanced Features:**
- Reference lines for targets
- Alerts for low stock
- Trend analysis
- Scenario planning with parameters

---

### **7.17 Tableau Certification Path**

#### Tableau Desktop Specialist
- **Level**: Entry
- **Focus**: Basic functionality
- **Duration**: 1 hour exam
- **Questions**: 30 multiple choice
- **Topics**: 
  - Connect to data
  - Visual analytics
  - Dashboard creation
  - Sharing insights

#### Tableau Certified Data Analyst
- **Level**: Intermediate
- **Focus**: Analysis and visualization
- **Prerequisites**: 3+ months experience
- **Topics**:
  - Advanced calculations
  - Statistical analysis
  - Dashboard interactivity
  - Best practices

#### Tableau Certified Professional
- **Level**: Advanced
- **Focus**: Complex scenarios
- **Prerequisites**: 9+ months experience
- **Topics**:
  - LOD calculations
  - Performance optimization
  - Data blending
  - Advanced dashboards

---

### **7.18 Tableau Learning Resources**

#### Official Resources
- **Tableau Public**: Free practice platform
- **Tableau Community**: Forums and Q&A
- **Tableau Training**: Official courses
- **Tableau Conference**: Annual event

#### Practice Datasets
- **Superstore** (built-in sample)
- **World Indicators**
- **Kaggle datasets**
- **data.world**

#### YouTube Channels
- Tableau Official
- Andy Kriebel
- Workout Wednesday
- Tableau Tim

#### Websites & Blogs
- VizWiz
- The Information Lab
- Tableau Public Gallery
- MakeoverMonday

---

### **🎯 Exercise 7.1: Build Your First Tableau Dashboard**

```
Task: Create E-commerce Sales Dashboard

Requirements:
1. Connect to orders dataset
2. Create 4 worksheets:
   - Sales trend (line chart)
   - Category breakdown (bar chart)
   - Regional map
   - Top 10 products (horizontal bar)
3. Combine into dashboard
4. Add filters: Date, Region, Category
5. Add KPI cards: Total Sales, Profit Margin, # Orders
6. Make interactive with actions
7. Add title and description
8. Format professionally

Bonus:
- Add parameters for metric selection
- Create calculated field for profit margin
- Add reference line for average
- Implement drill-down functionality
```

---

### **🎯 Exercise 7.2: Advanced Calculations**

```
Task: Customer Analytics

1. Create RFM Scores:
   - Recency: Days since last order
   - Frequency: Number of orders
   - Monetary: Total spent
   
2. Customer Lifetime Value:
   - Average order value * frequency * lifespan
   
3. Cohort Analysis:
   - Group by first purchase month
   - Track retention over time
   
4. YoY Growth:
   - Compare current vs previous year
   - Show percentage change
   
5. Create interactive story:
   - Introduce problem
   - Show analysis
   - Present insights
   - Recommend actions
```

---

## 🎯 Module 8: Real-World Projects {#module-8-projects}

### **Project 1: E-commerce Sales Analysis**

#### Objective
Analyze sales data to identify trends, best-performing products, and customer segments.

#### Tasks
1. Data cleaning and preprocessing
2. Exploratory data analysis
3. Revenue analysis by time, product, region
4. Customer segmentation (RFM)
5. Product performance analysis
6. Create Power BI dashboard
7. Create Tableau dashboard (bonus)

#### Deliverables
- Cleaned dataset
- Python analysis notebook
- SQL queries for key metrics
- Power BI dashboard
- Tableau dashboard (optional)
- Executive summary report

---

### **Project 2: Customer Churn Analysis**

#### Objective
Predict customer churn and identify at-risk customers.

#### Tasks
1. Feature engineering (recency, frequency, monetary)
2. Exploratory data analysis
3. Identify churn indicators
4. Customer segmentation
5. Create retention strategies
6. Dashboard with at-risk customer list

---

### **Project 3: Marketing Campaign Analysis**

#### Objective
Analyze marketing campaign effectiveness and ROI.

#### Tasks
1. Data integration from multiple sources
2. Calculate campaign metrics (CTR, conversion rate, ROI)
3. Compare campaigns
4. Customer journey analysis
5. Attribution modeling
6. Recommendations for future campaigns

---

### **Project 4: Supply Chain Analytics**

#### Objective
Optimize inventory and identify supply chain inefficiencies.

#### Tasks
1. Inventory turnover analysis
2. Demand forecasting
3. Supplier performance analysis
4. Lead time analysis
5. Cost optimization
6. Dashboard for inventory management

---

## 📅 Learning Roadmap {#learning-roadmap}

### **Months 1-2: Foundation**
- ✅ Week 1-2: Python basics
- ✅ Week 3-4: NumPy and Pandas fundamentals
- ✅ Week 5-6: Basic statistics
- ✅ Week 7-8: SQL basics and intermediate queries

### **Months 3-4: Core Skills**
- ✅ Week 9-10: Data cleaning and preprocessing
- ✅ Week 11-12: Feature engineering
- ✅ Week 13-14: EDA techniques
- ✅ Week 15-16: Advanced statistics and hypothesis testing

### **Months 5-6: Visualization & Tools**
- ✅ Week 17-18: Matplotlib and Seaborn
- ✅ Week 19-20: Power BI basics
- ✅ Week 21-22: DAX and data modeling
- ✅ Week 23-24: Dashboard design

### **Months 7-8: Tableau & Advanced Analytics**
- ✅ Week 25-26: Tableau basics and visualizations
- ✅ Week 27-28: Tableau calculations and dashboards
- ✅ Week 29-30: Time series analysis
- ✅ Week 31-32: Customer segmentation & A/B testing

### **Months 9-12: Advanced Techniques**
- ✅ Week 33-36: Advanced SQL & window functions
- ✅ Week 37-40: Advanced Tableau & Power BI
- ✅ Week 41-44: Statistical modeling
- ✅ Week 45-48: Capstone project preparation

### **Months 13-14: Projects & Portfolio**
- ✅ Week 49-52: Project 1 (E-commerce analysis)
- ✅ Week 53-56: Project 2 (Customer churn)
- ✅ Week 57-60: Project 3 (Marketing analytics)
- ✅ Week 61-64: Project 4 (Supply chain) + Portfolio building

---

## 🔧 Resources & Tools {#resources-tools}

### **Software & Tools**
- Python (Anaconda distribution)
- Jupyter Notebook / JupyterLab
- SQL Server / PostgreSQL / MySQL
- Power BI Desktop
- Tableau Desktop / Tableau Public
- Git/GitHub
- VS Code

### **Python Libraries**
```bash
pip install pandas numpy scipy scikit-learn
pip install matplotlib seaborn plotly
pip install sqlalchemy openpyxl
pip install statsmodels missingno
```

### **Learning Resources**
- Udemy course materials
- Kaggle datasets and competitions
- DataCamp practice exercises
- Stack Overflow
- Power BI documentation
- Tableau documentation
- SQL documentation
- Tableau Public Gallery

### **Practice Datasets**
- Kaggle datasets
- UCI Machine Learning Repository
- data.gov
- Google Dataset Search
- Company sample datasets

---

## ✅ Progress Checklist

### **Module 1: Python**
- [ ] Complete Python basics exercises
- [ ] Master NumPy operations
- [ ] Proficient in Pandas manipulations
- [ ] Build mini data analysis project

### **Module 2: Statistics**
- [ ] Understand all descriptive statistics
- [ ] Perform hypothesis testing
- [ ] Calculate confidence intervals
- [ ] Complete statistical analysis project

### **Module 3: Feature Engineering**
- [ ] Handle missing data appropriately
- [ ] Encode categorical variables
- [ ] Scale numerical features
- [ ] Create meaningful features

### **Module 4: EDA**
- [ ] Perform univariate analysis
- [ ] Perform bivariate analysis
- [ ] Create comprehensive visualizations
- [ ] Extract actionable insights

### **Module 5: SQL**
- [ ] Write complex queries with joins
- [ ] Use window functions
- [ ] Create CTEs
- [ ] Optimize query performance

### **Module 6: Power BI**
- [ ] Build data models
- [ ] Write DAX measures
- [ ] Create interactive dashboards
- [ ] Design professional reports

### **Module 7: Tableau**
- [ ] Master Tableau interface
- [ ] Create various visualizations
- [ ] Write calculated fields and LOD expressions
- [ ] Build interactive dashboards
- [ ] Create Tableau stories
- [ ] Optimize performance

### **Module 8: Projects**
- [ ] Complete all 4 projects
- [ ] Build portfolio on GitHub
- [ ] Create presentation materials
- [ ] Prepare for interviews

---

## 🎓 Final Tips

1. **Practice Daily** - 1-2 hours minimum
2. **Build Projects** - Apply what you learn
3. **Document Everything** - GitHub portfolio
4. **Join Communities** - Reddit, LinkedIn groups
5. **Ask Questions** - Stack Overflow, forums
6. **Stay Updated** - Follow data blogs and news
7. **Network** - Connect with other analysts
8. **Be Patient** - Mastery takes time

---

**Good luck on your Data Analytics journey! 📊🚀**

*Remember: The best way to learn is by doing. Complete all exercises and projects!*

