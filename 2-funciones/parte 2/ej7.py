# Crear una función que reciba un número y retorne True si el número es primo, False
# en caso contrario.

def es_primo(numero: int) -> bool:
    '''
    brief: Determina si un número es primo o no.\n

    numero: El número a evaluar.\n

    return: True si el número es primo, False en caso contrario.
    '''
    if numero < 2:
        return False
    for i in range (2, numero):
        if numero % i == 0:
            return False
    return True