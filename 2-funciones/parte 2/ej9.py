# Crear una función que imprima la tabla de multiplicar de un número recibido como
# parámetro. La función debe aceptar parámetros opcionales (inicio y fin) para definir
# el rango de multiplicación. Por defecto es del 1 al 10.

def tabla_multiplicar(numero: int, inicio: int = 1, fin: int = 10) -> None:
    '''
    brief: Imprime la tabla de multiplicar de un número en un rango determinado.\n

    numero: El número del cual se desea imprimir la tabla de multiplicar.\n
    inicio: El número desde el cual se inicia la multiplicación (opcional, por defecto es 1).\n
    fin: El número hasta el cual se realiza la multiplicación (opcional, por defecto es 10).\n

    return: None
    '''
    for i in range (inicio, fin + 1):
        resultado = numero * i
        print(f"{numero} x {i} = {resultado}")