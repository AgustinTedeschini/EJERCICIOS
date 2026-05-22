#Escribir una función que calcule el área de un rectángulo. La función recibe la base y
#la altura y retorna el área.

def calcular_area_rectangulo(base: float, altura: float) -> float:
    '''
    brief: Calcula el área de un rectángulo dado su base y altura.\n

    base: La longitud de la base del rectángulo.\n
    altura: La longitud de la altura del rectángulo.\n

    return: El área del rectángulo.
    '''
    area = base * altura
    return area