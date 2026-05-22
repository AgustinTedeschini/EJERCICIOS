# Ejercicio 3-3: Crear una función que permita determinar si un número es par o no. La
# función retorna “True” en caso afirmativo y “False en caso contrario. Probar en el
# programa principal realizando la invocación o llamada.

def es_par(numero: int) -> bool:
    '''
    brief: Determina si un número es par o no.\n

    numero: El número a evaluar.\n

    return: True si el número es par, False en caso contrario.
    '''
    return numero % 2 == 0

if es_par(int(input("Ingrese un número: "))) == True:
    print("El número es par.")
else:
    print("El número es impar.")