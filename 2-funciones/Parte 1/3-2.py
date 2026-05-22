# Ejercicio 3-2: Crear una función que pida el ingreso de un número y lo retorne.

def pedir_return_numero() -> int:
    '''
    brief: Pide el ingreso de un número y lo retorna.\n

    return: El número ingresado.
    '''
    numero = int(input("Ingrese un número: "))
    return numero

print(str(pedir_return_numero()))