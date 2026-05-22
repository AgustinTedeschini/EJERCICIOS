# Ejercicio 3-5: Realizar un programa en donde se puedan utilizar los prototipos de la
# función Restar en sus 4 combinaciones.
#  -Restar1(int, int)->int:
#  -Restar2()->int:
#  -Restar3(int, int):
#  -Restar4():

def restar1(numero1: int, numero2: int) -> int:
    '''
    brief: Resta dos números enteros y retorna el resultado.\n

    numero1: El primer número.\n
    numero2: El segundo número.\n

    return: La resta de numero1 y numero2.
    '''
    return numero1 - numero2

def restar2() -> int:
    '''
    brief: Pide el ingreso de dos números enteros, los resta y retorna el resultado.\n

    return: La resta de los dos números ingresados.
    '''
    numero1 = int(input("Ingrese el primer número: "))
    numero2 = int(input("Ingrese el segundo número: "))
    return numero1 - numero2

def restar3(numero1: int, numero2: int):
    '''
    brief: Resta dos números enteros y muestra el resultado por pantalla.\n

    numero1: El primer número.\n
    numero2: El segundo número.\n

    return: None
    '''
    print(str(numero1 - numero2))

def restar4():
    '''
    brief: Pide el ingreso de dos números enteros, los resta y muestra el resultado por pantalla.\n

    return: None
    '''
    numero1 = int(input("Ingrese el primer número: "))
    numero2 = int(input("Ingrese el segundo número: "))
    print(str(numero1 - numero2))

flag = True

while flag == True:
    opcion = input('''
    ELIGIR PROTOTIPO DE LA FUNCIÓN RESTAR:
        -1: Restar1(int, int)->int:
            (Resta dos números enteros y retorna el resultado)
        -2: Restar2()->int:
            (Pide el ingreso de dos números enteros, los resta y retorna el resultado)
        -3: Restar3(int, int):
            (Resta dos números enteros y muestra el resultado por pantalla)
        -4: Restar4():
            (Pide el ingreso de dos números enteros, los resta y muestra el resultado por pantalla)
        -5: Salir
    ''')

    if opcion == "1":
        numero1 = int(input("Ingrese el primer número: "))
        numero2 = int(input("Ingrese el segundo número: "))
        resultado = restar1(numero1, numero2)
        print(f"El resultado de la resta es: {resultado}")
    elif opcion == "2":
        resultado = restar2()
        print(f"El resultado de la resta es: {resultado}")
    elif opcion == "3":
        numero1 = int(input("Ingrese el primer número: "))
        numero2 = int(input("Ingrese el segundo número: "))
        restar3(numero1, numero2)
    elif opcion == "4":
        restar4()
    elif opcion == "5":
        flag = False
    else:
        print("Opción no válida. Por favor, elija una opción válida.")