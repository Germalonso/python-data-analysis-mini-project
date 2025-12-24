# 📊 Python Data Analysis Mini Project

Projeto de **Análise Exploratória de Dados (EDA)** desenvolvido em Python, com foco em **boas práticas de organização, modularização e execução via scripts**, simulando um fluxo real utilizado em projetos de **Data Science e Engenharia de Dados**.

O projeto foi inicialmente explorado em Jupyter Notebook e posteriormente **refatorado para um pipeline modular em Python**, eliminando dependências do ambiente interativo.

---

## 🚀 Tecnologias Utilizadas

- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Anaconda

---

## 🧠 Conceitos Aplicados

- Geração de dados sintéticos
- Limpeza e preparação de dados
- Engenharia de atributos
- Análise estatística e agregações
- Visualização de dados
- Modularização de código
- Execução via `main.py`
- Salvamento automático de outputs (sem interface gráfica)

---

## 📁 Estrutura do Projeto

```text
python-data-analysis-mini-project/
 ┣ src/
 ┃ ┣ data_loader.py        # Geração dos dados fictícios
 ┃ ┣ data_cleaning.py      # Limpeza e feature engineering
 ┃ ┣ analysis.py           # Análises e agregações
 ┃ ┣ visualization.py     # Criação e salvamento dos gráficos
 ┃ ┗ main.py               # Script principal de execução
 ┣ outputs/
 ┃ ┣ data/                # Resultados analíticos (CSV)
 ┃ ┗ plots/               # Gráficos gerados (PNG)
 ┣ requirements.txt
 ┗ README.md
