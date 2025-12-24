from data_loader import dsa_gera_dados_ficticios
from data_cleaning import preparar_dados
from analysis import (
    resumo_estatistico,
    top_10_produtos,
    faturamento_mensal,
    faturamento_por_estado,
    faturamento_por_categoria,
)
from visualization import (
    plot_faturamento_mensal,
    plot_faturamento_estado,
    plot_faturamento_categoria,
)

df = dsa_gera_dados_ficticios(500)
df = preparar_dados(df)

print(resumo_estatistico(df))
print(top_10_produtos(df))

plot_faturamento_mensal(faturamento_mensal(df))
plot_faturamento_estado(faturamento_por_estado(df))
plot_faturamento_categoria(faturamento_por_categoria(df))
