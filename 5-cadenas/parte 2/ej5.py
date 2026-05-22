# Crear una función que reciba una cadena por parámetro y suprima las
# vocales de la misma.

def suprimir_vocales(string:str)->str:
    string_sin_vocales = ""
    vocales = "aeiouAEIOU"
    for i in range(len(string)):
        for j in range(len(vocales)):
            if string[i] == vocales[j]:
                break
        else:
            string_sin_vocales += string[i]

    return string_sin_vocales

print(suprimir_vocales(input("Ingrese una cadena: ")))