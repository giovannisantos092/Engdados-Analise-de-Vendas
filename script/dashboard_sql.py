import duckdb

con = duckdb.connect("database/vendas.db")

# Quantidade de registros
total_vendas = con.execute("""
SELECT COUNT(*)
FROM vendas
""").fetchone()[0]

# Quantidade de clientes
clientes = con.execute("""
SELECT COUNT(DISTINCT email)
FROM vendas
""").fetchone()[0]

# Quantidade de produtos
produtos = con.execute("""
SELECT COUNT(DISTINCT product)
FROM vendas
""").fetchone()[0]

# Faturamento total
faturamento = con.execute("""
SELECT ROUND(SUM(revenue),2)
FROM vendas
""").fetchone()[0]

print(f"Total de registros: {total_vendas}")
print(f"Clientes: {clientes}")
print(f"Produtos: {produtos}")
print(f"Faturamento: R$ {faturamento}")