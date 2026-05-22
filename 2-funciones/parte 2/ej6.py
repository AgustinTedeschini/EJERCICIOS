#Diseña una función que calcule la potencia de un número. La función debe recibir la
# base y el exponente como argumentos y devolver el resultado

def calcular_potencia(base: float, exponente: int) -> float:
    '''
    brief: Calcula la potencia de un número dado una base y un exponente.\n

    base: El número base que se va a elevar a la potencia.\n
    exponente: El número entero que indica a qué potencia se va a elevar la base.\n

    return: El resultado de elevar la base al exponente.
    '''
    return base ** exponente