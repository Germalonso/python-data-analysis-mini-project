"""
Data loading module.

Author: Alonso Germano
"""

import pandas as pd
import numpy as np


def dsa_gera_dados_ficticios(num_registros: int = 600) -> pd.DataFrame:
    """
    Gera dados fictícios de vendas.
    """

    np.random.seed(42)

    datas = pd.date_range(start="2023-01-01", periods=num_registros)

    produtos = ["Notebook", "Smartphone", "Tablet", "Monitor", "Teclado"]
    categorias = ["Eletrônicos", "Informática"]
    estados = ["SP", "RJ", "MG", "PR", "RS"]

    dados = {
        "Data_Pedido": datas,
        "Produto": np.random.choice(produtos, num_registros),
        "Categoria": np.random.choice(categorias, num_registros),
        "Estado": np.random.choice(estados, num_registros),
        "Quantidade": np.random.randint(1, 10, num_registros),
        "Preco_Unitario": np.round(np.random.uniform(100, 5000, num_registros), 2),
    }

    return pd.DataFrame(dados)
