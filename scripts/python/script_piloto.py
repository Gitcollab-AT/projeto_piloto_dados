# IMPORTANTO AS BIBLIOTECAS

import pandas as pd

# DF

caminho = r"dados\tab_imdb.csv"
df = pd.read_csv(caminho, sep=",", encoding="UTF-8")

print(df.head())