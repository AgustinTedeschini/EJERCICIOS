contador_masculino_iot_ia = 0
contador_no_ia = 0

for i in range (0,10):
    nombre_empleado = input("Ingrese el nombre del empleado: ")
    edad_empleado = int(input("Ingrese la edad del empleado: "))
    while edad_empleado < 18:
        edad_empleado = int(input("Re-ingrese la edad del empleado: "))

    genero_empleado = input("Ingrese el género del empleado (Masculino - Femenino - Otro): ")
    while genero_empleado != "Masculino" and genero_empleado != "Femenino" and genero_empleado != "Otro":
        genero_empleado = input("Re-ingrese el género del empleado (Masculino - Femenino - Otro): ")

    tecnologia_votada = input("Ingrese la tecnología votada por el empleado (IA, RV/RA, IOT): ")
    while tecnologia_votada != "IA" and tecnologia_votada != "RV/RA" and tecnologia_votada != "IOT":
        tecnologia_votada = input("Re-ingrese la tecnología votada por el empleado (IA, RV/RA, IOT): ")

    if (genero_empleado == "Masculino" and (tecnologia_votada == "IA" or 
    tecnologia_votada == "IOT") and edad_empleado >= 25 and edad_empleado <= 50):
        contador_masculino_iot_ia += 1

    if (tecnologia_votada != "IA" and (genero_empleado != "Femenino" or (
    edad_empleado >= 33 and edad_empleado <= 40))):
        contador_no_ia += 1

    if (genero_empleado == "Masculino" and (edad_empleado > edad_masculino_mayor or i == 0)):
        edad_masculino_mayor = edad_empleado
        nombre_masculino_mayor = nombre_empleado
        tecnologia_masculino_mayor = tecnologia_votada

porcentaje_no_ia = (contador_no_ia * 100) / 10

print(f'''
1. La cantidad de empleados de género masculino que votaron por IOT o IA,
de entre 25 y 50 años es: {contador_masculino_iot_ia}

2. El porcentaje de empleados que no votaron por IA,
no femenino o entre 33 y 40 años es: {porcentaje_no_ia}%

3. El empleado masculino de mayor edad votó por: {tecnologia_masculino_mayor}
y su nombre es: {nombre_masculino_mayor}''')