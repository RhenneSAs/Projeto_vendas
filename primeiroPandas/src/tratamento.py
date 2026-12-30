import pandas as pd
import numpy as np

def tratar_dados(df):

    # Converter Date para datetime
    df["Date"] = pd.to_datetime(df["Date"])

    # Verificar duplicatas
    print("Duplicatas:", df.duplicated().sum())

    # Remover duplicatas
    df = df.drop_duplicates()

    # Remover valores nulos
    df = df.dropna()

    return df


# Ler o CSV original
df = pd.read_csv("dados/retail_sales_dataset.csv")

# Executar o tratamento
df = tratar_dados(df)

# Exportar o CSV tratado
df.to_csv("dados/vendas_tratadas.csv", index=False)

print("Dados tratados com sucesso!")