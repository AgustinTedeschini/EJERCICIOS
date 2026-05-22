#  Crear una función que le solicite al usuario el ingreso de un número entero y lo
# retorne

def solicitar_numero() -> int:
    '''
    brief: Solicita al usuario el ingreso de un número entero y lo retorna.\n

    return: El número entero ingresado por el usuario.
    '''
    numero = int(input("Ingrese un número entero: "))
    return numero