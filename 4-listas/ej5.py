# Desarrollar una función que reciba por parámetro la lista de edades, busque a las
# personas de menor edad (puede ser más de una) y las retorne. El programa
# principal deberá mostrar nombre y edad de los menores.

Nombres=[
"Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro",
"Antonio", "Eugenia", "Soledad", "Mario", "Mariela"]
edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]

def buscar_menores(lista_nombres: list, lista_edades: list) -> list:
    '''
    brief: Busca a las personas de menor edad en una lista de edades y retorna
    sus nombres y edades.\n

    lista_nombres: La lista de nombres de las personas.\n
    lista_edades: La lista de edades de las personas.\n

    return: Una lista de tuplas con el nombre y la edad de las personas de
    menor edad.
    '''
    menores = []

    for i in range(len(lista_edades)):
        if i == 0 or lista_edades[i] < edad_minima:
            edad_minima = lista_edades[i]

    for j in range(len(lista_edades)):
        if lista_edades[j] == edad_minima:
            menores.append((lista_nombres[j], lista_edades[j]))

    return menores

print(buscar_menores(Nombres, edades))