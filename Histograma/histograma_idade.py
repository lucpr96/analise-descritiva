import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
dados = pd.read_csv("../dados.csv")


# Criação do Histograma das variáveis Quantitativas do dataset - Variável Idade:

ax = sns.histplot(dados['Idade'])
ax.figure.set_size_inches(14, 6)
ax.set_title('Distribuição de Frequência - Idade', fontsize = 18)
ax.set_xlabel('Anos', fontsize = 14)

plt.show()