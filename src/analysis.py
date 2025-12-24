"""
Data analysis module.

Author: Alonso Germano
"""

import pandas as pd


def resumo_estatistico(df: pd.DataFrame) -> pd.DataFrame:
    resumo = df.describe()
    resumo.to_csv("outputs/data/resumo_estatistico.csv")
    return resumo


def top_10_produtos(df: pd.DataFrame) -> pd.DataFrame:
    resultado = (
        df.groupby("Produto")["Faturamento"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    resultado.to_csv("outputs/data/top_10_produtos.csv")
    return resultado



def faturamento_mensal(df: pd.DataFrame) -> pd.Series:
    faturamento = df.groupby("Mes")["Faturamento"].sum()
    faturamento.index = faturamento.index.astype(str)

    faturamento.to_csv("outputs/data/faturamento_mensal.csv")
    return faturamento



def faturamento_por_estado(df: pd.DataFrame) -> pd.Series:
    resultado = (
        df.groupby("Estado")["Faturamento"]
        .sum()
        .sort_values(ascending=False)
    )

    resultado.to_csv("outputs/data/faturamento_por_estado.csv")
    return resultado


def faturamento_por_categoria(df: pd.DataFrame) -> pd.Series:
    resultado = (
        df.groupby("Categoria")["Faturamento"]
        .sum()
        .sort_values(ascending=False)
    )

    resultado.to_csv("outputs/data/faturamento_por_categoria.csv")
    return resultado

