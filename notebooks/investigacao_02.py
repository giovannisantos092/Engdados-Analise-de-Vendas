import pandas as pd

df = pd.read_csv("tudo.csv")

print(df.groupby("product")["price_y"].nunique().head(20))