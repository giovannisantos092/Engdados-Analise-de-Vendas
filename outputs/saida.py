import duckdb

con = duckdb.connect("database/vendas.db")

top_produtos = con.execute("""
SELECT
    product,
    ROUND(SUM(revenue),2) AS faturamento
FROM vendas
GROUP BY product
ORDER BY faturamento DESC
LIMIT 10
""").fetchdf()

top_produtos.to_csv(
    "outputs/top_produtos.csv",
    index=False
)

print("Arquivo gerado!")