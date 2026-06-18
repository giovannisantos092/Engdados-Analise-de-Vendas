import pandas as pd

df = pd.read_csv("tudo.csv")

df["teste"] = df["price_x"] / df["price_y"]

print(
    df[[
        "product",
        "price_y",
        "quantity",
        "price_x",
        "teste"
    ]].head(20)
)