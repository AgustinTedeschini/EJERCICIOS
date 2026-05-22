# Ejercicio 3-7: Realizar un programa que: asigne a las variables numero1 y numero2
# los valores solicitados al usuario, valide los mismos entre 10 y 100, asigne a la
# variable operacion el valor solicitado al usuario: 's'-sumar, 'r'-restar (validar),realice
# la operación de dichos valores a través de una función. Mostrar el resultado por
# pantalla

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

def restar1(numero1: int, numero2: int) -> int:
    '''
    brief: Resta dos números enteros y retorna el resultado.\n

    numero1: El primer número.\n
    numero2: El segundo número.\n

    return: La resta de numero1 y numero2.
    '''
    return numero1 - numero2

def sumar(numero1: int, numero2: int) -> int:
    '''
    brief: Suma dos números enteros y retorna el resultado.\n

    numero1: El primer número.\n
    numero2: El segundo número.\n

    return: La suma de numero1 y numero2.
    '''
    return numero1 + numero2

numero1 = int(input("Ingrese el primer número (entre 10 y 100): "))
while validar_numero_en_rango(numero1, 10, 100) == False:
    numero1 = int(input("Ingrese el primer número (entre 10 y 100): "))

numero2 = int(input("Ingrese el segundo número (entre 10 y 100): "))
while validar_numero_en_rango(numero2, 10, 100) == False:
    numero2 = int(input("Ingrese el segundo número (entre 10 y 100): "))

operacion = input("Ingrese la operación a realizar ('s' para sumar, 'r' para restar): ")
while operacion != 's' and operacion != 'r':
    operacion = input("Ingrese la operación a realizar ('s' para sumar, 'r' para restar): ")

if operacion == 's':
    resultado = sumar(numero1, numero2)
    print(f"El resultado de la suma es: {resultado}")
else:
    resultado = restar1(numero1, numero2)
    print(f"El resultado de la resta es: {resultado}")