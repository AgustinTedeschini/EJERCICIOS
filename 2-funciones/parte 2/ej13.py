# Especializar las funciones del punto 10, 11, 12 para hacerlas reutilizables. Agregar
# validaciones

def determinar_str_int(string: str) -> bool:
    for i in string:
        if (i < "0" or i > "9") and i != "-" and i != "." and len(string) < 1:
            return False
    return True

def solicitar_numero() -> int:
    '''
    brief: Solicita al usuario el ingreso de un número entero y lo retorna.\n

    return: El número entero ingresado por el usuario.
    '''
    numero = input("Ingrese un número entero: ")
    if determinar_str_int(numero):
        return int(numero)
    else:
        print("Error: El valor ingresado no es un número entero válido.")

    return numero

def solicitar_numero_flotante() -> float:
    '''
    brief: Solicita al usuario el ingreso de un número flotante y lo retorna.\n

    return: El número flotante ingresado por el usuario.
    '''
    numero = input("Ingrese un número flotante: ")
    if determinar_str_int(numero):
        return float(numero)
    else:
        print("Error: El valor ingresado no es un número flotante válido.")

    return numero