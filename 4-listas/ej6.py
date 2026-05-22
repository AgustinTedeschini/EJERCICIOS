# Analizar los datos del archivo listas_personas.py. Utilizando el archivo
# listas_personas.py. Importar los nombres a una lista. Realizar una función que
# muestre los mismos.

from listas_personas import nombres

def mostrar_nombres(lista_nombres: list):
    for i in range(len(lista_nombres)):
        print(lista_nombres[i])

mostrar_nombres(nombres)