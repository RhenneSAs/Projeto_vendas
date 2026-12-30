import pandas as pd

# Caminho do arquivo CSV
CAMINHO = "Dados/retail_sales_dataset.csv"
LARGURA = 80

# Ajustes de exibição: evita colunas cortadas ou quebradas
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)


def titulo(texto):
    """Imprime um cabeçalho destacado para separar as seções."""
    print("\n" + "=" * LARGURA)
    print(texto.upper().center(LARGURA))
    print("=" * LARGURA)


def item(nome, valor):
    """Imprime uma linha no formato 'nome ........ valor'."""
    print(f"{nome:.<35} {valor}")


# Carregando os dados
df = pd.read_csv(CAMINHO)
df["Date"] = pd.to_datetime(df["Date"])

# 1. Visão geral
titulo("Visão geral")
item("Linhas", df.shape[0])
item("Colunas", df.shape[1])
item("Transações únicas", df["Transaction ID"].nunique())
item("Clientes únicos", df["Customer ID"].nunique())
item("Registros duplicados", df.duplicated().sum())
item("Primeira data", df["Date"].min().strftime("%d/%m/%Y"))
item("Última data", df["Date"].max().strftime("%d/%m/%Y"))

# 2. Colunas (substitui df.columns, df.info() e df.isnull().sum())
titulo("Colunas")
resumo = pd.DataFrame({
    "Tipo": df.dtypes.astype(str),
    "Não nulos": df.count(),
    "Ausentes": df.isnull().sum(),
    "Únicos": df.nunique(),
})
print(resumo.to_string())

# 3. Amostras
titulo("Primeiros registros")
print(df.head().to_string(index=False))

titulo("Últimos registros")
print(df.tail().to_string(index=False))

# 4. Estatísticas (transposta: uma variável por linha)
titulo("Estatísticas")
numericas = df.select_dtypes("number").drop(columns="Transaction ID")
print(numericas.describe().T.round(2).to_string())

# 5. Categorias
titulo("Categorias")
item("Produtos", ", ".join(df["Product Category"].dropna().unique()))
item("Gêneros", ", ".join(df["Gender"].dropna().unique()))

# 6. Conferência do valor total
titulo("Conferência: Quantity x Price per Unit")
df["calculado"] = df["Quantity"] * df["Price per Unit"]
colunas = ["Quantity", "Price per Unit", "Total Amount", "calculado"]
print(df[colunas].head(10).to_string(index=False))

# Confere todas as linhas, não só as 10 primeiras
divergentes = (df["Total Amount"] - df["calculado"]).abs() > 0.01
print()
item("Linhas com total divergente", divergentes.sum())
