import pandas as pd

# Load dataset
df = pd.read_csv("dataset/phishing.csv")

# First 5 rows
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Shape
print("\nShape:")
print(df.shape)

# Columns
print("\nColumns:")
print(df.columns)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Target column
print("\nLabel Counts:")
print(df["Label"].value_counts())