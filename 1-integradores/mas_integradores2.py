contador_clientes = 0
importe_bruto = 0
cantidad_alquiler_auto = 0
cantidad_alquiler_camioneta = 0
cantidad_alquiler_moto = 0
acumulador_kilometros_recorridos = 0
dias_alquiler_maximo = 0
acumulador_kilometros_auto = 0
acumulador_kilometros_camioneta = 0
acumulador_kilometros_moto = 0

flag = True

while flag == True:
    nombre = input("Ingrese el nombre del cliente: ")
    tipo_vehiculo = input("Ingrese el tipo de vehículo (auto, camioneta, moto): ")
    while tipo_vehiculo != "auto" and tipo_vehiculo != "camioneta" and tipo_vehiculo != "moto":
        tipo_vehiculo = input("Ingrese el tipo de vehículo (auto, camioneta, moto): ")
    
    dias_alquiler = int(input("Ingrese la cantidad de días de alquiler (entre 1 y 30): "))
    while dias_alquiler < 1 or dias_alquiler > 30:
        dias_alquiler = int(input("Ingrese la cantidad de días de alquiler (entre 1 y 30): "))
    
    precio_por_dia = float(input("Ingrese el precio por día (mayor a 0): "))
    while precio_por_dia <= 0:
        precio_por_dia = float(input("Ingrese el precio por día (mayor a 0): "))
    
    kilometros_recorridos = int(input("Ingrese los kilómetros recorridos (entre 0 y 5000): "))
    while kilometros_recorridos < 0 or kilometros_recorridos > 5000:
        kilometros_recorridos = int(input("Ingrese los kilómetros recorridos (entre 0 y 5000): "))
    
    forma_pago = input("Ingrese la forma de pago (efectivo, tarjeta, transferencia): ")
    while forma_pago != "efectivo" and forma_pago != "tarjeta" and forma_pago != "transferencia":
        forma_pago = input("Ingrese la forma de pago (efectivo, tarjeta, transferencia): ")
    
    cliente_frecuente = input("¿El cliente es frecuente? (sí/no): ")
    while cliente_frecuente != "sí" and cliente_frecuente != "no":
        cliente_frecuente = input("¿El cliente es frecuente? (sí/no): ")

    contador_clientes += 1

    alquiler_cliente = precio_por_dia * dias_alquiler
    importe_bruto += alquiler_cliente

    recargo_alquiler_camioneta = 0
    recargo_alquiler_kilometros = 0

    if kilometros_recorridos > 20000:
        recargo_alquiler_kilometros = alquiler_cliente * 0.10

    if tipo_vehiculo == "camioneta":
        recargo_alquiler_camioneta = alquiler_cliente * 0.20

    alquiler_cliente = alquiler_cliente + recargo_alquiler_camioneta + recargo_alquiler_kilometros

    if cliente_frecuente == "sí":
        alquiler_cliente = alquiler_cliente * 0.85

    if tipo_vehiculo == "auto":
        cantidad_alquiler_auto += 1
        acumulador_kilometros_auto += kilometros_recorridos
    elif tipo_vehiculo == "camioneta":
        cantidad_alquiler_camioneta += 1
        acumulador_kilometros_camioneta += kilometros_recorridos
    elif tipo_vehiculo == "moto":
        cantidad_alquiler_moto += 1
        acumulador_kilometros_moto += kilometros_recorridos

    if (cantidad_alquiler_auto > cantidad_alquiler_camioneta and 
    cantidad_alquiler_auto > cantidad_alquiler_moto):
        tipo_vehiculo_mayor_cantidad_alquileres = "auto"
    elif cantidad_alquiler_camioneta > cantidad_alquiler_moto:
        tipo_vehiculo_mayor_cantidad_alquileres = "camioneta"
    else:
        tipo_vehiculo_mayor_cantidad_alquileres = "moto"

    if (acumulador_kilometros_auto >= acumulador_kilometros_camioneta and
    acumulador_kilometros_auto >= acumulador_kilometros_moto):
        tipo_vehiculo_mayor_kilometros = "autos"
    elif acumulador_kilometros_camioneta >= acumulador_kilometros_moto:
        tipo_vehiculo_mayor_kilometros = "camionetas"
    else:
        tipo_vehiculo_mayor_kilometros = "motos"

    if contador_clientes == 1 or dias_alquiler > dias_alquiler_maximo:
        dias_alquiler_maximo = dias_alquiler
        nombre_cliente_mas_dias_alquiler = nombre

    if contador_clientes == 1 or alquiler_cliente > alquiler_maximo:
        alquiler_maximo = alquiler_cliente
        nombre_cliente_alquiler_maximo = nombre

    acumulador_kilometros_recorridos += kilometros_recorridos
    promedio_kilometros_recorridos = acumulador_kilometros_recorridos / contador_clientes

    if forma_pago == "tarjeta":
        contador_alquileres_tarjeta += 1

    ingresa_otro = input("¿Desea ingresar otro alquiler? (sí/no): ")
    if ingresa_otro != "sí":
        flag = False

print(f'''
a. el importe total bruto: ${importe_bruto}
    y el total final: ${alquiler_cliente}
b. El tipo de vehículo con mayor cantidad de alquileres: {tipo_vehiculo_mayor_cantidad_alquileres}
c. El nombre del cliente que más días alquiló en total: {nombre_cliente_mas_dias_alquiler}
d. El promedio de kilómetros recorridos fueron {promedio_kilometros_recorridos}
e. El tipo de vehículo que acumuló más kilómetros: {tipo_vehiculo_mayor_kilometros}
f. {contador_alquileres_tarjeta} alquileres fueron pagados con tarjeta.
g. El alquiler de mayor importe: {nombre_cliente_alquiler_maximo} con un monto de ${alquiler_maximo}
''')