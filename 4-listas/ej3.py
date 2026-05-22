# Desarrollar una función que pida 10 números dentro de un rango
# especificado, validar los números solicitados dentro de ese rango, guardar en una
# lista y retornarla. El programa principal debe invocar a la función y mostrar por
# pantalla el retorno

def pedir_numeros(rango_min: int, rango_max: int) -> list:
    '''
    brief: Solicita al usuario que ingrese 10 números dentro de un rango
    especificado, los almacena en una lista y la retorna.\n

    rango_min: El valor mínimo del rango.
    rango_max: El valor máximo del rango.

    return: Una lista con los 10 números ingresados por el usuario.
    '''
    números = []
    for i in range(10):
        número = int(input(f'Ingrese el número {i + 1} ({rango_min}-{rango_max}): '))
        while número < rango_min or número > rango_max:
            número = int(input
            (f'Número fuera de rango. Ingrese un número entre {rango_min} y {rango_max}.'))
        números.append(número)
    return números

print(pedir_numeros(1, 10))