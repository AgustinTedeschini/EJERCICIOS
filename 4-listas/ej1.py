# Desarrollar una función que pida 10 nombres de manera secuencial, los
# guarde en una lista y la retorne. El programa principal debe invocar a la función y
# mostrar por pantalla el retorno.

def pedir_nombres() -> list:
    '''
    brief: Solicita al usuario que ingrese 10 nombres, los almacena en una lista y la retorna.\n

    return: Una lista con los 10 nombres ingresados por el usuario.
    '''
    nombres = []
    for i in range(10):
        nombre = input(f'Ingrese el nombre {i + 1}: ')
        nombres.append(nombre)
    return nombres

print(pedir_nombres())