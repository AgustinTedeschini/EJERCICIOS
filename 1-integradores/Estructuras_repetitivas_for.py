Flag = True
while Flag == True:
    print('''
    1- Mostrar los números ascendentes desde el 1 al 10
    2- Mostrar los números descendentes desde el 10 al 1
    3- Ingresar un número. Mostrar los números desde 0 hasta el número ingresado.
    4- Ingresar un número y mostrar la tabla de multiplicar de ese número. Por
    5- Se ingresan un máximo de 10 números o hasta que el usuario ingrese el
    número 0. Mostrar la suma y el promedio de todos los números.
    6- Imprimir los números múltiplos de 3 entre el 1 y el 10
    7- Mostrar los números pares que hay desde la unidad hasta el número 50
    8- Realizar un programa que permita mostrar una pirámide de números. Por
    9- Ingresar un número. Mostrar todos los divisores que hay desde el 1 hasta
    el número ingresado. Mostrar la cantidad de divisores encontrados.
    10- Ingresar un número. Determinar si el número es primo o no.
    11- Ingresar un número. Mostrar cada número primo que hay entre el 1 y el
    número ingresado. Informar cuántos números primos se encontraron.
    12- Salir
    ''')

    opcion = (input("Ingrese una opcion del menu: "))
    if opcion == "1":
        for i in range (1, 11):
            print(i)

    elif opcion == "2":
        for i in range (10, 0, -1):
            print(i)

    elif opcion == "3":
        numero_ingresado = int(input("Ingrese un número: "))
        for i in range (0, numero_ingresado + 1):
            print(i)

    elif opcion == "4":
        numero_ingresado = int(input("Ingrese un número: "))    
        for i in range (0, 11):
            resultado = numero_ingresado * i
            print(f"{numero_ingresado} x {i} = {resultado}")

    elif opcion == "5":
        acumulador = 0
        for i in range (0, 10):
            numero_ingresado = int(input("Ingrese un número: "))
            if numero_ingresado == 0:
                break
            else:
                acumulador = acumulador + numero_ingresado
            cantidad_numeros = i
        promedio = acumulador / cantidad_numeros
        print(f'''La suma de los números ingresados es: {acumulador}
El promedio de los números ingresados es: {promedio}''')

    elif opcion == "6":
        for i in range (0, 11, 3):
            print(i)

    elif opcion == "7":
        numero_ingresado = int(input("Ingrese un número: ")) 
        for i in range (numero_ingresado, 51):
            if i % 2 == 0:
                print(i)

    elif opcion == "8":
        numero_ingresado = int(input("Ingrese un número: ")) 
        string = ""
        for i in range (1, numero_ingresado + 1):
            string += str(i)
            print(string)

    elif opcion == "9":
        numero_ingresado = int(input("Ingrese un número: ")) 
        for i in range (1, numero_ingresado + 1):
            if numero_ingresado % i == 0:
                print(i)

    elif opcion == "10":
        numero_ingresado = int(input("Ingrese un número: ")) 
        for i in range (2, numero_ingresado):
            if numero_ingresado % i == 0:
                print("El número no es primo")
                break
        else:
            print("El número es primo")

    elif opcion == "11":
        numero_ingresado = int(input("Ingrese un número: "))
        cantidad_primos = 0
        for i in range (2, numero_ingresado + 1):
            for j in range (2, i):
                if i % j == 0:
                    break
            else:
                print(i)
                cantidad_primos += 1
        print(f"Se encontraron {cantidad_primos} números primos.")

    elif opcion == "12":
        Flag = False