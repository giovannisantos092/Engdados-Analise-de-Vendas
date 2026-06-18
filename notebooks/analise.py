import pandas as pd

df = pd.read_csv("../data/tudo.csv")

print(df.head())

print("\n Colunas: ")
print(df.columns)

print("\n Quantidade de registros")
print(len(df))