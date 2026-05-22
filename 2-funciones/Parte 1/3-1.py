# Ejercicio 3-1: Crear una función que muestre por pantalla el número que recibe
# como parámetro.

def mostrar_numero(numero: int) -> None:
    '''
    brief: Muestra por pantalla el número recibido como parámetro.\n

    numero: El número a mostrar.\n

    return: None
    '''
    print(str(numero))

mostrar_numero(int(input("Ingrese un número: ")))