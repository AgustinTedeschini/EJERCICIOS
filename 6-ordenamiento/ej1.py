Nombres = ["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "Mariela"]
Edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]

#Desarrollar una función que realice el ordenamiento de las listas por nombre de manera ascendente.

def ordenar_por_nombre(nombres:list, edades:list)->None:
    for i in range(len(nombres)-1):
        for j in range(i+1, len(nombres)):
            if nombres[i] > nombres[j]:
                aux = nombres[i]
                nombres[i] = nombres[j]
                nombres[j] = aux
                aux = edades[i]
                edades[i] = edades[j]
                edades[j] = aux

ordenar_por_nombre(Nombres, Edades)
print(Nombres, Edades)