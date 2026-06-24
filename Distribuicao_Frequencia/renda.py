import pandas as pd
import numpy as np
import seaborn as sns
import hypothesis
import pytest
import matplotlib.pyplot as plt
from pandas.conftest import ascending

dados = pd.read_csv("../dados.csv")


# Tabela de Distribuição de Frequência da Variável Renda.

A = "Acima de 20 SM"
B = "De 10 a 20 SM"
C = "De 4 a 10 SM"
D = "De 2 a 4 SM"
E = "Até 2 SM"

# Onde SM é o valor do salário mínimo. SM = R$ 788,00
a = "Acima de 15.760"
b = "De 7.880 a 15.760"
c = "De 3.152 a 7.880"
d = "De 1.576 a 3.152"
e = "Até 1.576"


# 1 - Definição dos intervalos das Classes em reais (R$)
classes = [
    dados.Renda.min(),
    2 * 788,
    5 * 788,
    15 * 788,
    25 * 788,
    dados.Renda.max(),
]

print(classes)



# 2 - Definição dos labels dos intervalos das classes
labels = ['E', 'D', 'C', 'B', 'A']

print(labels)



# 3 - Construção da Coluna de Frequências:
frequencia = pd.cut(
    x=dados.Renda,
    bins=classes,
    labels=labels,
    include_lowest=True
).value_counts()

print(frequencia)


# 4 - Construção da Coluna de Percentuais:
percentual = pd.cut(
    x=dados.Renda,
    bins=classes,
    labels=labels,
    include_lowest=True
).value_counts(normalize = True) * 100

print(percentual)


# 5 - Junção das Colunas de Frequência e Percentual, com ordenação das linhas conforme os labels das classes
distribuicao_frequencia_renda = pd.DataFrame(
    {'Frequência': frequencia, 'Percentual (%)': percentual}
)
print(distribuicao_frequencia_renda.sort_index(ascending = False).reset_index(drop = True))



# 6 - Construção do gráfico de Barras para visualização das informações da Tabela de Frequência:
grafico = distribuicao_frequencia_renda['Frequência'].plot.bar(
    width = 1, color = 'blue', alpha = 0.4, edgecolor = 'black', linewidth = 1.5, figsize = (14,6)
)

plt.show()












