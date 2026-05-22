# Desarrollar una función que reciba una letra y una cadena.
# Debe retornar las veces que la letra está incluida en el texto.

def contar_letra_en_cadena(letra: str, cadena: str) -> int:
    '''
    brief: Cuenta las veces que una letra específica aparece en una cadena de texto.\n

    letra: La letra a contar en la cadena.\n
    cadena: La cadena de texto donde se realizará la búsqueda.\n

    return: El número de veces que la letra aparece en la cadena.
    '''
    contador = 0
    for i in cadena:
        if i == letra:
            contador += 1
    return contador

letra = input("Ingrese la letra a contar: ")
cadena = input("Ingrese la cadena de texto: ")
print(contar_letra_en_cadena(letra, cadena))