# Projeto de Engenharia de Dados - Análise de Vendas

## Sobre o Projeto

Este projeto foi desenvolvido com o objetivo de praticar conceitos básicos de Engenharia de Dados utilizando Python, Pandas, SQL e DuckDB.

A base de dados utilizada contém informações de vendas, produtos e clientes. Durante o projeto foram realizadas etapas de exploração, transformação e análise dos dados.

---

## Tecnologias Utilizadas

* Python
* Pandas
* DuckDB
* SQL
* Visual Studio Code

---

## Estrutura do Projeto

```text
first-project/
│
├── data/
│   └── tudo.csv
│
├── database/
│   └── vendas.db
│
├── script/
│   ├── etl_01.py
│   ├── etl_02_duckdb.py
│   ├── consultas.py
│   └── dashboard_sql.py
│
└── README.md
```

---

## Etapas do Projeto

### 1. Exploração dos Dados

Inicialmente foi realizada uma análise da base para entender:

* Quantidade de registros
* Quantidade de clientes
* Quantidade de produtos
* Estrutura das colunas

---

### 2. Transformação dos Dados

Foi criada uma coluna chamada `revenue` para representar o faturamento.

```python
df["revenue"] = df["price_y"] * df["quantity"]
```

---

### 3. Carga dos Dados

Após a transformação, os dados foram carregados em um banco DuckDB.

Tabela criada:

```sql
vendas
```

---

### 4. Consultas SQL

Foram desenvolvidas consultas para:

* Top 10 produtos por faturamento
* Quantidade total de registros
* Quantidade de clientes
* Quantidade de produtos
* Faturamento total

---

## Resultados Obtidos

| Indicador         | Valor             |
| ----------------- | ----------------- |
| Registros         | 44.500            |
| Clientes          | 4.000             |
| Produtos          | 200               |
| Faturamento Total | R$ 211.718.730,18 |

---

## Aprendizados

Durante este projeto pratiquei:

* Leitura de arquivos CSV
* Manipulação de dados com Pandas
* Criação de métricas de negócio
* Conceitos básicos de ETL
* Utilização do DuckDB
* Consultas SQL
* Organização de projetos de dados

---

## Próximos Passos

Algumas melhorias que podem ser implementadas futuramente:

* Exportação dos resultados para CSV
* Criação de gráficos
* Utilização de arquivos Parquet
* Integração com AWS
* Automatização da pipeline

---

## Autor

Giovanni Augusto da Silva Santos

Projeto desenvolvido para fins de estudo em Engenharia de Dados.
