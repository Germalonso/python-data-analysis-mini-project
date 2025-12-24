"""
Data cleaning and feature engineering module.

Author: Alonso Germano
"""

import pandas as pd


def preparar_dados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpa e prepara os dados para análise.
    """

    # Garante tipo datetime
    df["Data_Pedido"] = pd.to_datetime(df["Data_Pedido"])

    # Engenharia de atributos
    df["Faturamento"] = df["Quantidade"] * df["Preco_Unitario"]

    # Cria coluna mês (usada nos gráficos)
    df["Mes"] = df["Data_Pedido"].dt.to_period("M")

    return df
