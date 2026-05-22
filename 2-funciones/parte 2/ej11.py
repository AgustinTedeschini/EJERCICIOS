# Crear una función que le solicite al usuario el ingreso de un número flotante y lo
# retorne.

def solicitar_numero_flotante() -> float:
    '''
    brief: Solicita al usuario el ingreso de un número flotante y lo retorna.\n

    return: El número flotante ingresado por el usuario.
    '''
    numero = float(input("Ingrese un número flotante: "))
    return numero
