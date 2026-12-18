# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 5
# Question Number: 5.1
# Program Name:  End-to-End Sales Data Cleaning & Aggregation
import pandas as pd
import numpy as np

# Step 1: Create Sales Dataset
data = {
    'Order_ID': range(101, 116),
    'Date': [
        '2026-01-01', '2026-01-02', '2026-01-03',
        '2026-01-04', '2026-01-05', '2026-01-06',
        '2026-01-07', '2026-01-08', '2026-01-09',
        '2026-01-10', '2026-01-11', '2026-01-12',
        '2026-01-13', '2026-01-14', '2026-01-15'
    ],
    'Region': [
        'North', 'South', 'East', 'West', 'North',
        'South', 'East', 'West', 'North', 'South',
        'East', 'West', 'North', 'South', 'East'
    ],
    'Category': [
        'Electronics', 'Clothing', 'Furniture',
        'Electronics', 'Clothing', 'Furniture',
        'Electronics', 'Clothing', 'Furniture',
        'Electronics', 'Clothing', 'Furniture',
        'Electronics', 'Clothing', 'Furniture'
    ],
    'Product': [
        'Laptop', 'Shirt', 'Chair', 'Mobile',
        'Jeans', 'Table', 'Tablet', 'Shoes',
        'Sofa', 'Camera', 'Jacket', 'Desk',
        'Headphone', 'T-Shirt', 'Bed'
    ],
    'Units_Sold': [
        5, 10, np.nan, 3, 8, 4, 6, 12,
        2, 7, 9, 5, 4, 6, 3
    ],
    'Unit_Price': [
        50000, 800, 5000, np.nan, 1200,
        7000, 15000, 2000, 25000, 30000,
        2500, 9000, 1500, 600, 20000
    ]
}

df = pd.DataFrame(data)

# Step 2: Add 2 duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Step 3: Remove Duplicate Rows
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# Step 4: Handle Missing Values
df['Units_Sold'] = df['Units_Sold'].fillna(
    df['Units_Sold'].median()
)

df['Unit_Price'] = df['Unit_Price'].fillna(
    df['Unit_Price'].median()
)

df['Region'] = df['Region'].fillna(
    df['Region'].mode()[0]
)

df['Category'] = df['Category'].fillna(
    df['Category'].mode()[0]
)

# Step 5: Calculate Total Sales using Series Arithmetic
df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']

print("\nCleaned Sales Dataset:")
print(df)

# Step 6: Demonstrate Series Alignment
units = df['Units_Sold']
prices = df['Unit_Price']

aligned_sales = units * prices

print("\nSales using Series Alignment:")
print(aligned_sales)

# Step 7: Filtering using loc
print("\nNorth Region Sales:")
print(df.loc[df['Region'] == 'North'])

# Step 8: Indexing using iloc
print("\nFirst 5 Rows:")
print(df.iloc[0:5])

# Step 9: GroupBy Region
print("\nRegion-wise Sales Summary:")

region_summary = df.groupby('Region').agg(
    Total_Revenue=('Total_Sales', 'sum'),
    Average_Sales=('Total_Sales', 'mean'),
    Total_Orders=('Order_ID', 'count')
)

print(region_summary)

# Step 10: GroupBy Category
print("\nCategory-wise Sales Summary:")

category_summary = df.groupby('Category').agg(
    Total_Revenue=('Total_Sales', 'sum'),
    Average_Sales=('Total_Sales', 'mean'),
    Total_Orders=('Order_ID', 'count')
)

print(category_summary)

# Step 11: Statistical Description
print("\nStatistical Description:")
print(df.describe())

# Step 12: Save Cleaned Dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")