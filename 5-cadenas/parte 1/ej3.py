# Desarrollar una función “char_at” que recibe una cadena y un número.
# Se debe retornar el caracter en la posición indicada por el número si ésta es válida.

def char_at(cadena: str, posicion: int) -> str:
    '''
    brief: Retorna el carácter en la posición indicada de una cadena, si la posición es válida.\n

    cadena: La cadena de texto de la cual se extraerá el carácter.\n
    posicion: El índice de la posición del carácter a retornar (0-based).\n

    return: El carácter en la posición indicada si es válida, o un mensaje de error si no lo es.
    '''
    if posicion < 0 or posicion >= (len(cadena) - 1):
        return "Posición no válida."
    
    return cadena[posicion]

cadena = input("Ingrese la cadena de texto: ")
posicion = int(input("Ingrese la posición del carácter a obtener: "))
print(char_at(cadena, posicion))