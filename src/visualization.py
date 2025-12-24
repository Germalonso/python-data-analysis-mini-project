import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_style("whitegrid")

OUTPUT_DIR = "outputs/plots"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def plot_faturamento_mensal(faturamento: pd.Series) -> None:
    plt.figure(figsize=(12, 6))
    faturamento.plot(marker="o")
    plt.title("Faturamento Mensal")
    plt.xlabel("Mês")
    plt.ylabel("Faturamento")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/faturamento_mensal.png")
    plt.close()


def plot_faturamento_estado(faturamento: pd.Series) -> None:
    plt.figure(figsize=(12, 7))
    faturamento.plot(kind="bar")
    plt.title("Faturamento por Estado")
    plt.xlabel("Estado")
    plt.ylabel("Faturamento")

    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/faturamento_por_estado.png")
    plt.close()


def plot_faturamento_categoria(faturamento: pd.Series) -> None:
    plt.figure(figsize=(10, 6))
    faturamento.plot(kind="bar")
    plt.title("Faturamento por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Faturamento")

    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/faturamento_por_categoria.png")
    plt.close()
