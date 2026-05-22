# Realizar una función recursiva que permita realizar la suma de los dígitos de un número:

def suma_digitos(numero: int) -> int:
    '''
    brief: Calcula la suma de los dígitos de un número utilizando recursión.\n

    numero: El número del cual se sumarán los dígitos.\n

    return: La suma de los dígitos del número.
    '''
    if numero < 10:
        return numero
    else:
        return (numero % 10) + suma_digitos(numero // 10)