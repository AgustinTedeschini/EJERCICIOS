# Crear una función que (utilizando la función del punto 11 de la guía de For),
# muestre todos los números primos comprendidos entre entre la unidad y un número
# ingresado como parámetro. La función retorna la cantidad de números primos
# encontrados.

def cantidad_primo(numero: int) -> int:
    '''
    brief: Cuenta la cantidad de números primos entre 2 y el número ingresado.\n

    numero: El número a evaluar.\n

    return: La cantidad de números primos encontrados.
    '''
    cantidad_primos = 0
    for i in range (2, numero + 1):
        for j in range (2, i):
            if i % j == 0:
                break
        else:
            cantidad_primos += 1
    return cantidad_primos