# Desarrollar una función que reciba una cadena y dos índices.
# Se debe retornar la cadena que va entre las posiciones indicadas por los índices.
# Si las posiciones no son válidas se debe informar.

def extraer_subcadena(cadena: str, indice_inicio: int, indice_fin: int) -> str:
    '''
    brief: Extrae una subcadena de una cadena dada, utilizando los índices de inicio y fin proporcionados.\n

    cadena: La cadena de texto de la cual se extraerá la subcadena.\n
    indice_inicio: El índice de inicio para la extracción (inclusive).\n
    indice_fin: El índice de fin para la extracción (exclusive).\n

    return: La subcadena extraída si los índices son válidos, o un mensaje de error si no lo son.
    '''
    if indice_inicio < 0 or indice_fin > len(cadena) or indice_inicio >= indice_fin:
        return "Índices no válidos."
    
    return cadena[indice_inicio:indice_fin]

cadena = input("Ingrese la cadena de texto: ")
indice_inicio = int(input("Ingrese el índice de inicio: "))
indice_fin = int(input("Ingrese el índice de fin: "))
print(extraer_subcadena(cadena, indice_inicio, indice_fin))