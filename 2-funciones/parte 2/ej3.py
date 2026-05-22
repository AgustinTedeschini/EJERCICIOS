# Crea una función que verifique si un número dado es par o impar. La función debe
# imprimir un mensaje indicando si el número es par o impar

def es_par(numero: int):
    '''
    brief: Determina si un número es par o no.\n

    numero: El número a evaluar.\n

    return: True si el número es par, False en caso contrario.
    '''
    if numero % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")