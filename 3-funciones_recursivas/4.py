# Realizar una función para calcular el número de Fibonacci de un número ingresado por consola. La
# función deberá seguir el siguiente prototipo:

def fibonacci(numero: int) -> int:
    '''
    brief: Calcula el número de Fibonacci de un número utilizando recursión.\n

    numero: El número del cual se calculará el Fibonacci.\n

    return: El número de Fibonacci correspondiente al número ingresado.
    '''
    if numero == 0:
        resultado = 0
    elif numero == 1:
        resultado = 1
    else:
        resultado = fibonacci(numero - 1) + fibonacci(numero - 2)
    
    return resultado