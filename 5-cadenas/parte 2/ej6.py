# Crear una función para contar cuántas veces aparece una subcadena dentro
# de una cadena.

def contar_subcadena(cadena:str, subcadena:str)->int:
    contador = 0
    for i in range(len(cadena)-len(subcadena)+1):
        for j in range(len(subcadena)):
            if cadena[i+j] != subcadena[j]:
                break
        else:
            contador += 1

    return contador

print(contar_subcadena(input("Ingrese la cadena: "), input("Ingrese la subcadena: ")))