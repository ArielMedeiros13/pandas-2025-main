import pandas as pd

idades = [
    18, 22, 30, 25, 40,
    25, 28, 35, 19, 31,
    32, 27, 29, 24, 26,
]

nomes = [
    'Ana', 'Bruno', 'Carla', 'Daniel', 'Eduardo',
    'Fernanda', 'Gustavo', 'Helena', 'Igor', 'Juliana',
    'Karla', 'Leonardo', 'Mariana', 'Nicolas', 'Olivia',
]

series_idades = pd.Series(idades)
series_nomes = pd.Series(nomes)

df = pd.DataFrame({
    'Nome': series_nomes,
    'Idade': series_idades
})

print(df)
