import ej8

flag = True

while flag == True:
    print('''
    1-Importar listas
    2- Listar los datos de los usuarios de México
    3- Listar los nombre, mail y teléfono de los usuarios de Brasil
    4- Listar los datos del/los usuario/s más joven/es
    5- Obtener un promedio de edad de los usuarios
    6- De los usuarios de Brasil, listar los datos del usuario de mayor edad
    7- Listar los datos de los usuarios de México y Brasil cuyo código postal
    sea mayor a 8000
    8- Listar nombre, mail y teléfono de los usuarios italianos mayores a 40 años.
    9- Salir
    ''')

    opcion = int(input("Ingrese una opción: "))

    if opcion == 1:
        import listas_personas
        print("Listas importadas correctamente")
    elif opcion == 2:
        ej8.listar_datos_mexico()
    elif opcion == 3:
        ej8.listar_datos_brazil()
    elif opcion == 4:
        ej8.listar_menores()
    elif opcion == 5:
        print(ej8.promediar(listas_personas.edades))
    elif opcion == 6:
        ej8.listar_mayores_brazil()
    elif opcion == 7:
        ej8.listar_datos_mx_br()
    elif opcion == 8:
        ej8.listar_italianos_mayores_40()
    elif opcion == 9:
        flag = False