# Escribe una función que calcule el área de un círculo. La función debe recibir el radio
# como parámetro y devolver el área.

def calcular_area_circulo(radio: float) -> float:
    '''
    brief: Calcula el área de un círculo dado su radio.\n

    radio: La longitud del radio del círculo.\n

    return: El área del círculo.
    '''
    area = 3.1416 * (radio * radio)
    return area