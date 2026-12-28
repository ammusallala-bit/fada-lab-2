import pandas as pd
import numpy as np

# 1. Load dataset from CSV file
df = pd.read_csv("sales_data.csv")

print("Original Dataset:")
print(df)

# 2. Inspect dataset
print("\nDataset Information:")
df.info()

print("\nDataset Description:")
print(df.describe())

# 3. Handle missing values
df["Units"] = df["Units"].fillna(df["Units"].mean())
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

print("\nAfter Handling Missing Values:")
print(df)

# 4. Remove duplicate records
df = df.drop_duplicates()

print("\nCleaned Dataset:")
print(df)

# 5. Filter data (Products with Sales above 10000)
print("\nProducts with Sales above 10000:")
print(df[df["Sales"] > 10000])

# 6. Sort data by Sales (descending)
print("\nSorted by Sales:")
print(df.sort_values(by="Sales", ascending=False))

# 7. Group and aggregate
print("\nCategory-wise Average Sales:")
print(df.groupby("Category")["Sales"].mean())

# 8. NumPy vectorised calculation (Projected 2x Sales)
sales_array = df["Sales"].astype(int).to_numpy()

print("\nNumPy Vectorised Calculation:")
print(sales_array * 2)

# 9. Python loop calculation (Projected 2x Sales)
print("\nPython Loop Calculation:")
for sale in sales_array:
    print(sale * 2)

# 10. Save cleaned dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully to cleaned_sales.csv!")
