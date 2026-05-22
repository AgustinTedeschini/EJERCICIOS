#Crea una función que verifique si un número dado es par o impar. La función retorna
# True si el número es par, False en caso contrario.

def es_par(numero: int) -> bool:
    '''
    brief: Determina si un número es par o no.\n

    numero: El número a evaluar.\n

    return: True si el número es par, False en caso contrario.
    '''
    return numero % 2 == 0