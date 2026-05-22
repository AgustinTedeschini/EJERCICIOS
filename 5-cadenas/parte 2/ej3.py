# Crear una función que reciba como parámetro una cadena y determine si la
# misma es o no un palíndromo. Deberá retornar un valor booleano indicando
# lo sucedido.

def determinar_palindromo(string:str)->bool:
    string_invertido = ""
    for i in range(len(string)-1, -1, -1):
        string_invertido += string[i]

    return string == string_invertido

print(determinar_palindromo(input("Ingrese una palindromo: ")))
