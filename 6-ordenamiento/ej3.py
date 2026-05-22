Estudiantes =["Ana","Luis","Juan","Sol","Roberto","Sonia","María","Sofia",
"Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "María"]
Apellidos =["Sosa","Gutierrez","Alsina","Martinez","Sosa","Ramirez","Perez","Lopez","Arregui"
,"Mitre","Andrade","Loza","Antares","Roca","Perez"]
Nota = [8,4,9,10,8,6,4,8,7,5,6,7,10,4,8]

# Desarrollar una función que realice el ordenamiento de las listas por apellido de
# manera ascendente, si el apellido es el mismo, debe ordenar por nombre de manera
# ascendente, si el nombre también es el mismo, debe ordenar por nota de manera
# descendente.

def ordenar_por_apellido_nombre_nota(apellidos:list, nombres:list, notas:list)->None:
    for i in range(len(apellidos)-1):
        for j in range(i+1, len(apellidos)):
            if apellidos[i] > apellidos[j]:
                aux = apellidos[i]
                apellidos[i] = apellidos[j]
                apellidos[j] = aux
                aux = nombres[i]
                nombres[i] = nombres[j]
                nombres[j] = aux
                aux = notas[i]
                notas[i] = notas[j]
                notas[j] = aux
            elif apellidos[i] == apellidos[j]:
                if nombres[i] > nombres[j]:
                    aux = nombres[i]
                    nombres[i] = nombres[j]
                    nombres[j] = aux
                    aux = notas[i]
                    notas[i] = notas[j]
                    notas[j] = aux
                elif nombres[i] == nombres[j]:
                    if notas[i] > notas[j]:
                        aux = notas[i]
                        notas[i] = notas[j]
                        notas[j] = aux