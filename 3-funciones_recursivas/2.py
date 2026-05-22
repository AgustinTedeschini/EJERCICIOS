# Realizar una función recursiva que calcule la potencia de un número:

def potencia(base: int, exponente: int) -> int:
    '''
    brief: Calcula la potencia de un número utilizando recursión.\n

    base: El número base.\n
    exponente: El exponente al que se elevará la base.\n

    return: El resultado de elevar la base al exponente.
    '''
    if exponente == 0:
        return 1
    elif exponente < 0:
        return 1 / potencia(base, -exponente)
    else:
        return base * potencia(base, exponente - 1)
