import pandas as pd
import matplotlib.pyplot as plt
# Read the cleaned dataset
df = pd.read_excel("cleaned_dataset.xlsx")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())
# Basic Statistics
print("\nBasic Statistics:")
print(df.describe())
print("\nMissing Values:")
print(df.isnull().sum())
# Mean of numeric columns
print("\nMean:")
print(df.mean(numeric_only=True))

# Median of numeric columns
print("\nMedian:")
print(df.median(numeric_only=True))

# Count of values
print("\nCount:")
print(df.count())
# Product trend
print("\nMost Sold Products:")
print(df["Product"].value_counts())

# Payment method trend
print("\nPayment Methods:")
print(df["PaymentMethod"].value_counts())

# Order status trend
print("\nOrder Status:")
print(df["OrderStatus"].value_counts())
# Box Plot
plt.figure(figsize=(8,5))
plt.boxplot(df["TotalPrice"])
plt.title("Box Plot of Total Price")
plt.ylabel("Total Price")
plt.show()