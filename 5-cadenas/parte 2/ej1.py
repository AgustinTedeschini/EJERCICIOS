# Crear una función que reciba como parámetro una cadena y determine la
# cantidad de vocales que hay de cada una (individualmente). La función
# retornará una matriz indicando en la columna 1 cada vocal, y en la columna 2
# la cantidad.

def contar_vocales(cadena: str) -> list:
    '''
    brief: Cuenta la cantidad de vocales (a, e, i, o, u) en una cadena de texto y retorna una matriz con el resultado.\n

    cadena: La cadena de texto donde se realizará la búsqueda de vocales.\n

    return: Una matriz (lista de listas) donde cada sublista contiene una vocal y su respectiva cantidad.
    '''
    vocales = ['a', 'e', 'i', 'o', 'u']
    contador_a = 0
    contador_e = 0
    contador_i = 0
    contador_o = 0
    contador_u = 0

    for i in cadena:
        if i.lower() == 'a':
            contador_a += 1
        elif i.lower() == 'e':
            contador_e += 1
        elif i.lower() == 'i':
            contador_i += 1
        elif i.lower() == 'o':
            contador_o += 1
        elif i.lower() == 'u':
            contador_u += 1

    resultado = [
    ['a', contador_a],
    ['e', contador_e],
    ['i', contador_i],
    ['o', contador_o],
    ['u', contador_u]
    ]
    return resultado

print(contar_vocales(input("Ingrese una cadena de texto: ")))
