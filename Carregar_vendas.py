"""
Script para criar tabelas e carregar vendas.csv no PostgreSQL.
Uso: py carregar_vendas.py
"""

import psycopg2
import pandas as pd
from psycopg2.extras import execute_values

# Conexao
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="vendas",
    user="postgres",
    password="Gabriel.28091999"
)
conn.autocommit = False
cur = conn.cursor()
print("Conectado ao banco vendas.")

# Criar tabelas
statements = [
    """CREATE TABLE IF NOT EXISTS clientes (
        customer_id   VARCHAR(20)  PRIMARY KEY,
        customer_name VARCHAR(100) NOT NULL,
        segment       VARCHAR(50)  NOT NULL
    )""",
    """CREATE TABLE IF NOT EXISTS produtos (
        product_id   VARCHAR(30)  PRIMARY KEY,
        product_name VARCHAR(255) NOT NULL,
        category     VARCHAR(50)  NOT NULL,
        sub_category VARCHAR(50)  NOT NULL
    )""",
    """CREATE TABLE IF NOT EXISTS pedidos (
        order_id    VARCHAR(20)  PRIMARY KEY,
        order_date  DATE         NOT NULL,
        ship_date   DATE,
        ship_mode   VARCHAR(50),
        customer_id VARCHAR(20)  NOT NULL REFERENCES clientes(customer_id),
        country     VARCHAR(50),
        city        VARCHAR(100),
        state       VARCHAR(100),
        postal_code VARCHAR(20),
        region      VARCHAR(50)
    )""",
    """CREATE TABLE IF NOT EXISTS itens_pedido (
        row_id     INT           PRIMARY KEY,
        order_id   VARCHAR(20)   NOT NULL REFERENCES pedidos(order_id),
        product_id VARCHAR(30)   NOT NULL REFERENCES produtos(product_id),
        sales      NUMERIC(12,4) NOT NULL,
        quantity   INT           NOT NULL,
        discount   NUMERIC(5,4)  NOT NULL DEFAULT 0,
        profit     NUMERIC(12,4) NOT NULL
    )""",
    "CREATE INDEX IF NOT EXISTS idx_pedidos_customer   ON pedidos(customer_id)",
    "CREATE INDEX IF NOT EXISTS idx_pedidos_order_date ON pedidos(order_date)",
    "CREATE INDEX IF NOT EXISTS idx_itens_order        ON itens_pedido(order_id)",
    "CREATE INDEX IF NOT EXISTS idx_itens_product      ON itens_pedido(product_id)",
]

for s in statements:
    cur.execute(s)
print("Tabelas criadas.")

# Ler CSV
df = pd.read_csv("vendas.csv")
df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]
for col in ["order_date", "ship_date"]:
    df[col] = pd.to_datetime(df[col], dayfirst=True, errors="coerce")
print(f"{len(df)} linhas lidas do CSV.")

# Inserir clientes
clientes = df[["customer_id", "customer_name", "segment"]].drop_duplicates("customer_id")
execute_values(cur,
    "INSERT INTO clientes VALUES %s ON CONFLICT (customer_id) DO NOTHING",
    clientes.itertuples(index=False, name=None))
print(f"{len(clientes)} clientes inseridos.")

# Inserir produtos
produtos = df[["product_id", "product_name", "category", "sub_category"]].drop_duplicates("product_id")
execute_values(cur,
    "INSERT INTO produtos VALUES %s ON CONFLICT (product_id) DO NOTHING",
    produtos.itertuples(index=False, name=None))
print(f"{len(produtos)} produtos inseridos.")

# Inserir pedidos
pedidos = df[["order_id","order_date","ship_date","ship_mode",
              "customer_id","country","city","state","postal_code","region"]].drop_duplicates("order_id")
execute_values(cur,
    "INSERT INTO pedidos VALUES %s ON CONFLICT (order_id) DO NOTHING",
    [tuple(None if pd.isna(v) else v for v in r) for r in pedidos.itertuples(index=False, name=None)])
print(f"{len(pedidos)} pedidos inseridos.")

# Inserir itens
itens = df[["row_id","order_id","product_id","sales","quantity","discount","profit"]]
execute_values(cur,
    "INSERT INTO itens_pedido VALUES %s ON CONFLICT (row_id) DO NOTHING",
    [tuple(r) for r in itens.itertuples(index=False, name=None)])
print(f"{len(itens)} itens inseridos.")

# Commit
conn.commit()
cur.close()
conn.close()
print("\nCarga concluida com sucesso!")