# Desarrollar una función que reciba por parámetro, una lista de números
# y un número especificado. La misma debe buscar el número especificado en la lista
# y retornar “True” si existe.

from listas_personas import edades

def buscar_numero_en_lista(lista: list, numero: int) -> bool:
    '''
    brief: Busca un número especificado en una lista de números y retorna
    "True" si existe.\n

    lista: La lista de números donde se realizará la búsqueda.\n
    numero: El número que se desea buscar en la lista.\n

    return: "True" si el número existe en la lista, "False" en caso contrario.
    '''
    for i in lista:
        if i == numero:
            return True
    return False

print(buscar_numero_en_lista(edades, int(input("Ingrese un número a buscar: "))))