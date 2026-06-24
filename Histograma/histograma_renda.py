import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
dados = pd.read_csv("../dados.csv")


# Criação do Histograma das variáveis Quantitativas do dataset - Variável Altura:

ax = sns.histplot(dados['Renda'])
ax.figure.set_size_inches(14, 6)
ax.set_title('Distribuição de Frequência - Renda', fontsize = 18)
ax.set_xlabel('R$', fontsize = 14)

plt.show()