# Crear una función que reciba una cadena y un caracter. La función deberá
# devolver el índice en el que se encuentre la primera incidencia de dicho
# caracter, o -1 en caso de que no esté.

def encontrar_indice_caracter(cadena: str, caracter: str) -> int:
    '''
    brief: Encuentra el índice de la primera incidencia de un carácter específico en una cadena de texto.\n

    cadena: La cadena de texto donde se realizará la búsqueda.\n
    caracter: El carácter a buscar en la cadena.\n

    return: El índice de la primera incidencia del carácter si se encuentra, o -1 si no se encuentra.
    '''
    for i in range(len(cadena)):
        if cadena[i] == caracter:
            return i
    return -1

caracter = input("Ingrese el carácter a buscar: ")
cadena = input("Ingrese la cadena de texto: ")
print(encontrar_indice_caracter(cadena, caracter))