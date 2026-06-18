import pandas as pd
import duckdb

# Ler CSV
df = pd.read_csv("data/tudo.csv")

# Criar coluna revenue
df["revenue"] = df["price_y"] * df["quantity"]

# Conectar ao banco
con = duckdb.connect("database/vendas.db")

# Criar tabela
con.execute("""
CREATE OR REPLACE TABLE vendas AS
SELECT * FROM df
""")

print("Tabela criada com sucesso!")

# Quantidade de registros
resultado = con.execute("""
SELECT COUNT(*)
FROM vendas
""").fetchall()

print(resultado)