# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 4
# Question Number: 4.3
# Program Name:  NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

# Step 1: Generate Random Data

np.random.seed(42)

data = np.random.randint(100, 500, 120)

print("1D Array:")
print(data)

# Step 2: Reshape into 30x4 Matrix

matrix = data.reshape(30, 4)

print("\n30 Days and 4 Stores Matrix:")
print(matrix)

# Step 3: Weekly View

weekly = matrix.reshape(3, 10, 4)

print("\nWeekly Matrix:")
print(weekly)

# Step 4: Row Wise Statistics

print("\n===== ROW WISE STATISTICS =====")

print("Row Sum:")
print(np.sum(matrix, axis=1))

print("Row Mean:")
print(np.mean(matrix, axis=1))

print("Row Standard Deviation:")
print(np.std(matrix, axis=1))

# Step 5: Column Wise Statistics

print("\n===== COLUMN WISE STATISTICS =====")

print("Column Sum:")
print(np.sum(matrix, axis=0))

print("Column Mean:")
print(np.mean(matrix, axis=0))

print("Column Standard Deviation:")
print(np.std(matrix, axis=0))

print("Maximum Index:")
print(np.argmax(matrix, axis=0))

# Step 6: Slicing

print("\nFirst Week Data:")
print(weekly[0])

print("\nFirst Store Data:")
print(matrix[:, 0])

print("\nFirst 5 Days:")
print(matrix[:5, :])

# Step 7: Boolean Indexing

threshold = np.percentile(matrix, 90)

outliers = matrix[matrix > threshold]

print("\n90th Percentile:", threshold)

print("Outliers:")
print(outliers)

# Step 8: Broadcasting

percentage = (matrix / matrix.sum(axis=1, keepdims=True)) * 100

print("\nPercentage Share:")
print(percentage)

# Add 18% Tax

taxed_data = matrix * 1.18

print("\nData After 18% Tax:")
print(taxed_data)

# Step 9: Replace Invalid Values

matrix_float = matrix.astype(float)

matrix_float[0, 0] = np.nan
matrix_float[1, 1] = np.nan

print("\nArray With Invalid Values:")
print(matrix_float)

# Calculate Median

median = np.nanmedian(matrix_float, axis=0)

# Replace NaN using column median

indices = np.where(np.isnan(matrix_float))

matrix_float[indices] = median[indices[1]]

print("\nAfter Replacing Invalid Values:")
print(matrix_float)