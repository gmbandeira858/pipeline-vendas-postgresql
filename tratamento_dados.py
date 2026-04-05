import pandas as pd

# 1. Ler o CSV original
df = pd.read_csv("C:/py/vendas_tratado.csv", encoding="utf-8", sep=",")

# 2. Remover espaços extras nos nomes das colunas
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_").str.replace(";", "")

# 3. Tratar datas
df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True, errors="coerce")
df["ship_date"] = pd.to_datetime(df["ship_date"], dayfirst=True, errors="coerce")

# 4. Transformar colunas numéricas para o tipo correto
numeric_cols = ["postal_code", "sales", "quantity", "discount", "profit"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")  # converte e coloca NaN nos inválidos

# 5. Remover linhas com dados críticos faltando
df = df.dropna(subset=["order_id", "order_date", "ship_date", "sales", "quantity", "profit"])

# 6. Garantir tipos inteiros nas colunas que precisam
df["row_id"] = df["row_id"].fillna(0).astype(int)
df["quantity"] = df["quantity"].astype(int)
df["postal_code"] = df["postal_code"].astype(int)

# 7. Salvar CSV tratado
df.to_csv("C:/py/vendas_final.csv", index=False, sep=",", encoding="utf-8")

# 8. Mostrar informações rápidas
print(df.head())
print(df.info())
print(df.describe())