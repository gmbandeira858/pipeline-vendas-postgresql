# 📊 Pipeline de Dados de Vendas — PostgreSQL + Power BI

Projeto de engenharia e análise de dados que cobre todo o ciclo: da ingestão de um arquivo CSV bruto até a visualização em dashboard, passando por tratamento com Python, modelagem relacional em PostgreSQL e conexão com Power BI.

---

## 🗂️ Estrutura do Projeto

```
pipeline-vendas-postgresql/
│
├── dados/
│   └── vendas.csv               # Dataset original (9.994 registros)
│
├── scripts/
│   ├── tratamento_dados.py      # Limpeza e tratamento com Pandas
│   └── carregar_vendas.py       # Carga dos dados no PostgreSQL
│
├── sql/
│   └── vendas_schema.sql        # Schema completo com tabelas e índices
│
└── README.md
```

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.14** — tratamento de dados e carga no banco
- **Pandas** — limpeza, tipagem e transformação do CSV
- **PostgreSQL 18** — banco de dados relacional
- **psycopg2** — conexão Python ↔ PostgreSQL
- **pgAdmin 4** — administração e queries SQL
- **Power BI Desktop** — dashboard e visualizações

---

## 🔄 Etapas do Pipeline

### 1. Tratamento dos Dados (Python + Pandas)
- Leitura do CSV original com encoding UTF-8
- Normalização dos nomes das colunas
- Conversão de datas (`order_date`, `ship_date`)
- Conversão e validação de colunas numéricas
- Remoção de linhas com dados críticos ausentes
- Exportação do CSV tratado

### 2. Modelagem Relacional (PostgreSQL)
O dataset foi normalizado em **4 tabelas**:

| Tabela | Descrição |
|---|---|
| `clientes` | 793 clientes únicos com segmento |
| `produtos` | 1.862 produtos com categoria e sub-categoria |
| `pedidos` | Cabeçalho dos pedidos com localização e modo de envio |
| `itens_pedido` | 9.994 linhas de venda com sales, quantity, discount e profit |

**Relacionamentos:**
- `itens_pedido` → `pedidos` (order_id)
- `itens_pedido` → `produtos` (product_id)
- `pedidos` → `clientes` (customer_id)

### 3. Carga dos Dados
- Importação do CSV via `COPY` no PostgreSQL
- População das tabelas normalizadas via `INSERT INTO ... SELECT DISTINCT`

### 4. Análises SQL
Exemplos de queries executadas:

```sql
-- Vendas: mínimo, máximo e média
SELECT MIN(sales), MAX(sales), AVG(sales) FROM vendas;

-- Quantidade: mínimo, máximo e média
SELECT MIN(quantity), MAX(quantity), AVG(quantity) FROM vendas;

-- Top 10 produtos por receita
SELECT p.product_name, SUM(i.sales) AS total_vendas
FROM itens_pedido i
JOIN produtos p ON p.product_id = i.product_id
GROUP BY p.product_name
ORDER BY total_vendas DESC
LIMIT 10;

-- Lucro por categoria
SELECT p.category, SUM(i.profit) AS lucro_total
FROM itens_pedido i
JOIN produtos p ON p.product_id = i.product_id
GROUP BY p.category
ORDER BY lucro_total DESC;
```

### 5. Dashboard (Power BI)
- Conexão direta ao PostgreSQL via Power BI Desktop
- Importação das 4 tabelas normalizadas
- Relacionamentos configurados no modelo de dados

---

## 📈 Resultados

| Métrica | Valor |
|---|---|
| Total de registros | 9.994 |
| Clientes únicos | 793 |
| Produtos únicos | 1.862 |
| Venda mínima | $ 0,44 |
| Venda máxima | $ 22.638,48 |
| Ticket médio | $ 229,86 |
| Quantidade média por pedido | 3,79 itens |

---

## ▶️ Como Reproduzir

**Pré-requisitos:**
- Python 3.x
- PostgreSQL instalado e rodando
- Power BI Desktop

**Instalação das dependências:**
```bash
py -m pip install pandas psycopg2-binary
```

**Passos:**
1. Clone o repositório
2. Execute `scripts/tratamento_dados.py` para tratar o CSV
3. Crie o banco de dados no PostgreSQL
4. Execute `scripts/carregar_vendas.py` para carregar os dados
5. Abra o Power BI e conecte em `localhost` → banco `vendas`

---

## 👤 Autor

**Gabriel Bandeira**  
[github.com/gmbandeira858](https://github.com/gmbandeira858)
