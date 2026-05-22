#Define una función que encuentre el máximo de tres números. La función debe
# aceptar tres argumentos y devolver el número más grande.

def maximo_de_tres(num1: int, num2: int, num3: int) -> int:
    '''
    brief: Encuentra el número máximo entre tres números dados como parámetros.\n

    num1: El primer número a comparar.\n
    num2: El segundo número a comparar.\n
    num3: El tercer número a comparar.\n

    return: El número más grande entre los tres números proporcionados.
    '''
    if num1 > num2 and num1 > num3:
        return num1
    elif num2 > num1 and num2 > num3:
        return num2
    else:
        return num3