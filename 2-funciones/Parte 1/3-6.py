# Ejercicio 3-6: Realizar un programa que: asigne a la variable numero1 un valor
# solicitado al usuario, valide el mismo entre 10 y 100, realice un descuento del 5% a
# dicho valor a través de una función llamada realizarDescuento(). Mostrar el resultado
# por pantalla. Atención: pueden reutilizarse funciones ya creadas.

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


def realizar_descuento(numero: int, descuento: int) -> float:
    '''
    brief: Realiza un descuento del 5% al número recibido como parámetro.\n

    numero: El número al que se le aplicará el descuento.\n

    return: El número con el descuento aplicado.
    '''
    return numero * (1 - (descuento / 100))

numero1 = int(input("Ingrese un número entre 10 y 100: "))
if validar_numero_en_rango(numero1, 10, 100) == True:
    resultado = realizar_descuento(numero1, 5)
    print(f"El número con el descuento aplicado es: {resultado}")
else:
    print("El número ingresado no está dentro del rango permitido.")