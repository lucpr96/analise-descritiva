import pandas as pd
import numpy as np
import seaborn as sns
from tabulate import tabulate
import matplotlib.pyplot as plt


dados = pd.read_csv("../dados.csv")


# Analise Descritiva da Variável Renda, com associação das variáveis de Sexo e Cor:


# Dicionário:

sexo = {
    0: 'Masculino',
    1: 'Feminino'
}

cor = {
    0: 'Indígena',
    2: 'Branca',
    4: 'Preta',
    6: 'Amarela',
    8: 'Parda',
    9: 'Sem declaração'
}


# 1 - Média Aritimética:
media_renda = dados.Renda.mean()

print(f'A média da variável Renda é: {media_renda}')


# 2 - Mediana:
mediana_renda = dados.Renda.median()

print(f'A mediana da variável Renda é: {mediana_renda}')


# 3 - Moda:
moda_renda = dados.Renda.mode()[0]

print(f'A moda da variável Renda é: {moda_renda}')


# 4 - Desvio Médio Absoluto:
desvio_absoluto_renda = dados['Renda'].sub(media_renda).abs().mean()

print(f'O Desvio Médio Absoluto da variável Renda é: {desvio_absoluto_renda}')


# 5 - Variância:
variancia_renda = dados.Renda.var()

print(f'A Variância da variável Renda é: {variancia_renda}')


# 6 - Desvio Padrão:
desvio_padrao_renda = dados.Renda.std()

print(f'O Desvio Padrão da variável Renda é: {desvio_padrao_renda}')


# 7 - Media, Mediana e Valor Máximo da variável Renda, segundo as variáveis Sexo e Cor.
renda_estatistica_por_sexo_e_cor = pd.crosstab(dados.Cor, dados.Sexo, values = dados.Renda, aggfunc = {'mean', 'median', 'max'})
renda_estatistica_por_sexo_e_cor.rename(index = cor, inplace = True)
renda_estatistica_por_sexo_e_cor.rename(columns = sexo, inplace = True)

print(tabulate(renda_estatistica_por_sexo_e_cor, headers = 'keys', tablefmt = 'grid'))



# 8 - Obtendo as Medidas de Dispersão da variável Renda, segundo as variáveis Sexo e Cor.
renda_dispersao_por_sexo_e_cor = pd.crosstab(dados.Cor, dados.Sexo, values = dados.Renda, aggfunc = {'var', 'std'})
renda_dispersao_por_sexo_e_cor.rename(index = cor, inplace = True)
renda_dispersao_por_sexo_e_cor.rename(columns = sexo, inplace = True)

print(tabulate(renda_dispersao_por_sexo_e_cor, headers = 'keys', tablefmt = 'grid'))



# 9 - Construção do Boxplot da variável Renda, segundo Sexo e Cor.
dados_plot = dados.query('Renda < 10000').copy()

dados_plot['Cor'] = dados_plot['Cor'].map(cor)
dados_plot['Sexo'] = dados_plot['Sexo'].map(sexo)

ax = sns.boxplot(
    x='Renda',
    y='Cor',
    hue='Sexo',
    data=dados_plot,
    orient='h'
)

plt.show()

