import pandas as pd

df = pd.read_csv("tudo.csv")

# Datas
df["created_at"] = pd.to_datetime(df["created_at"])

# Faturamento
df["revenue"] = df["price_y"] * df["quantity"]

print(df[[
    "product",
    "price_y",
    "quantity",
    "revenue"
]].head())

# Top 10 produtos por faturamento
top_produtos = (
    df.groupby("product")
      .agg({
          "quantity": "sum",
          "revenue": "sum"
      })
      .sort_values("revenue", ascending=False)
)

print("\nTOP 10 PRODUTOS")
print(top_produtos.head(10))

# Top 10 clientes por faturamento
top_clientes = (
    df.groupby("email")
      .agg({
          "revenue": "sum"
      })
      .sort_values("revenue", ascending=False)
)

print("\nTOP 10 CLIENTES")
print(top_clientes.head(10))