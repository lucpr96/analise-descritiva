import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


dados = pd.read_csv("../dados.csv")


# O dicionário:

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

anos_de_estudo = {
    1: 'Sem instrução e menos de 1 ano',
    2: '1 ano',
    3: '2 anos',
    4: '3 anos',
    5: '4 anos',
    6: '5 anos',
    7: '6 anos',
    8: '7 anos',
    9: '8 anos',
    10: '9 anos',
    11: '10 anos',
    12: '11 anos',
    13: '12 anos',
    14: '13 anos',
    15: '14 anos',
    16: '15 anos ou mais',
    17: 'Não determinados'
}

uf = {
    11: 'Rondônia',
    12: 'Acre',
    13: 'Amazonas',
    14: 'Roraima',
    15: 'Pará',
    16: 'Amapá',
    17: 'Tocantins',
    21: 'Maranhão',
    22: 'Piauí',
    23: 'Ceará',
    24: 'Rio Grande do Norte',
    25: 'Paraíba',
    26: 'Pernambuco',
    27: 'Alagoas',
    28: 'Sergipe',
    29: 'Bahia',
    31: 'Minas Gerais',
    32: 'Espírito Santo',
    33: 'Rio de Janeiro',
    35: 'São Paulo',
    41: 'Paraná',
    42: 'Santa Catarina',
    43: 'Rio Grande do Sul',
    50: 'Mato Grosso do Sul',
    51: 'Mato Grosso',
    52: 'Goiás',
    53: 'Distrito Federal'
}


# 1 - Construção de Tabela de Frequência Cruzada entre as variáveis Sexo e Cor.
frequencia_cruzada = pd.crosstab(dados.Sexo, dados.Cor)
frequencia_cruzada.rename(index = sexo, inplace = True)
frequencia_cruzada.rename(columns = cor, inplace = True)

print(frequencia_cruzada)


# 2 - Construção da Tabela de Percentual Cruzado entre as variáveis Sexo e Cor.
percentual_cruazado = pd.crosstab(dados.Sexo, dados.Cor, normalize = True) * 100
percentual_cruazado.rename(index = sexo, inplace = True)
percentual_cruazado.rename(columns = cor, inplace = True)

print(percentual_cruazado)

# 6:11