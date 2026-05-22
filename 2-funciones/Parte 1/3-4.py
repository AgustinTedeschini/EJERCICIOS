# Ejercicio 3-4: Especializar la función del punto 3.1 y 3.2 para que valide el número en
# un rango determinado pasado por parámetro “desde”-“hasta”.

def validar_numero_en_rango(numero: int, min: int, max: int) -> bool:
    '''
    brief: Valida si el número recibido como parámetro 
    está dentro del rango especificado.\n

    numero: El número a validar.\n
    min: El límite inferior del rango.\n
    max: El límite superior del rango.\n

    return: True si el número está dentro del rango, False en caso contrario.
    '''
    if numero >= min and numero <= max:
        return True
    else:
        return False