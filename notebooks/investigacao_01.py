import pandas as pd

df = pd.read_csv("tudo.csv")

print("Valores únicos de price_y:")
print(df["price_y"].nunique())

print("\nPrimeiros valores:")
print(df["price_y"].unique()[:20])

print("\nValores únicos de product:")
print(df["product"].nunique())