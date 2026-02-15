#%%
from operator import index
import pandas as pd

idades = [
    18, 22, 30, 25, 40,
    25, 28, 35, 19, 31,
    32, 27, 29, 24, 26,
]

indexs = [
    'Ana', 'Bruno', 'Carla', 'Daniel', 'Eduardo',
    'Fernanda', 'Gustavo', 'Helena', 'Igor', 'Juliana',
    'Karla', 'Leonardo', 'Mariana', 'Nicolas', 'Olivia',
]

series_idades = pd.Series(idades, index=indexs)
print(series_idades)

#%%
series_idades = series_idades.sort_values() # Ordenando a série
print(series_idades)

#%%
series_idades.iloc[-1] # Acessando o último elemento da série ordenada
#%%
series_idades.iloc[:3] # Acessando os três primeiros elementos da série ordenada

#%%
series_idades.iloc[-3:] # Acessando os três últimos elementos da série ordenada

#%%
