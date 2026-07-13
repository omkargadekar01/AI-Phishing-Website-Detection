import pandas as pd

df = pd.read_csv("dataset/phishing.csv")

print(df.head())

print("\n----------------------------")

print(df.shape)

print("\n----------------------------")

print(df.columns)

print("\n----------------------------")

print(df.info())