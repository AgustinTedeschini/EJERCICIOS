# Desarrollar una función que inicialice una lista de 10 números en 0, pida
# posición y número a guardar al usuario, lo guarde en una lista en la posición
# solicitada aleatoriamente y la retorne. El programa principal debe invocar a la
# función y mostrar por pantalla el retorno.

def inicializar_lista() -> list:
    '''
    brief: Inicializa una lista de 10 números en 0, pide posición y número a 
    guardar al usuario, lo guarda en una lista en la posición solicitada 
    y la retorna.\n

    return: La lista con el número guardado en la posición solicitada.
    '''
    lista = [0] * 10
    posicion = int(input("Ingrese la posición (0-9) donde desea guardar el número: "))
    numero = int(input("Ingrese el número que desea guardar: "))
    
    if posicion >= 0 and posicion < len(lista):
        lista[posicion] = numero
    else:
        print("Posición inválida. Por favor ingrese un número entre 0 y 9.")
    
    return lista

print(inicializar_lista())