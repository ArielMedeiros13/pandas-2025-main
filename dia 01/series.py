#%%

idades = [
    15, 22, 35, 45,
    52, 18, 27, 33,
    41, 60, 29, 38,
]

media = sum(idades) / len(idades)
print(f"A média de idade é: {media:.2f}")

diffs = 0
for i in idades:
    diffs += (i - media) ** 2

    variancia = diffs / len(idades)

print(f"A variância é: {variancia:.2f}")

#%%

import pandas as pd

series_idades = pd.Series(idades)
print(series_idades)

#%%

series_idades.mean()
series_idades.var()
print(f"A média de idade é: {series_idades.mean():.2f}")
print(f"A variância é: {series_idades.var():.2f}")

summary_idades = series_idades.describe()
print(summary_idades)
