import pandas as pd

df = pd.read_csv("tudo.csv")

print("\nInformações gerais:")
print(df.info())

print("\nEstatísticas:")
print(df.describe())

print("\nProdutos únicos:")
print(df["product"].nunique())

print("\nClientes únicos:")
print(df["email"].nunique())

print("\nVendas únicas:")
print(df["sale_id"].nunique())

print(df[["price_x", "price_y", "quantity"]].head(10))