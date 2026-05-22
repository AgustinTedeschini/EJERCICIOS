# Crear una función que reciba como parámetro una cadena y suprima los
# caracteres repetidos.

def suprimir_caracteres_repetidos(string:str)->str:
    string_usados = ""
    for i in range(len(string)):
        for j in range(len(string_usados)):
            if string[i] == string_usados[j]:
                break
        else:
            string_usados += string[i]

    return string_usados

print(suprimir_caracteres_repetidos(input("Ingrese una cadena: ")))
