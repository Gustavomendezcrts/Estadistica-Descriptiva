import pandas as pd

df = pd.read_excel('Encuesta_uso_redes.xlsx', sheet_name = 'Base 1')    

muestra = df.shape[0] #Número de filas
print(muestra)