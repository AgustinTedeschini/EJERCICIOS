cantidad_de_unidades_vendidas = 0
precio_unitario = 0

importe_cuenta_actual = 0
importe_total_bruto = 0

venta_maxima_tarjeta = 0
acumulador_precio_unitario = 0

contador_pago_efectivo = 0
contador_pago_tajeta = 0
contador_pago_transferencia = 0

for i in range(0,26):
    tipo_de_producto = input("ingrese el tipo de producto (alimento, limpieza, perfumeria): ")
    while tipo_de_producto != "alimento" and tipo_de_producto != "limpieza" and tipo_de_producto != "perfumeria":
        tipo_de_producto = input("RE-ingrese el tipo de producto (alimento, limpieza, perfumeria): ")

    cantidad_de_unidades_vendidas = int(input("ingrese la cantidad de unidades vendidas: "))
    while cantidad_de_unidades_vendidas < 1 or cantidad_de_unidades_vendidas > 20: 
        cantidad_de_unidades_vendidas = int(input("RE-ingrese la cantidad de unidades vendidas: "))

    precio_unitario = int(input("ingrese el costo unitario: "))
    while precio_unitario < 0:
        precio_unitario = int(input("RE-ingrese el costo unitario: "))

    forma_de_pago = input("ingrese la forma de pago (efectivo, tarjeta, transferencia): ")
    while forma_de_pago != "efectivo" and forma_de_pago != "tarjeta" and forma_de_pago != "transferencia":
        forma_de_pago = input("RE-ingrese la forma de pago (efectivo, tarjeta, transferencia): ")
    
    importe_cuenta_actual = cantidad_de_unidades_vendidas * precio_unitario
    importe_total_bruto = importe_total_bruto + importe_cuenta_actual

    if forma_de_pago == "efectivo":
        descuento_venta_efectivo = importe_cuenta_actual * 0.05
        importe_cuenta_actual = importe_cuenta_actual - descuento_venta_efectivo
        contador_pago_efectivo += 1
    elif forma_de_pago == "transferencia":
        contador_pago_transferencia += 1
    elif i == 0 or importe_cuenta_actual > venta_maxima_tarjeta:
        venta_maxima_tarjeta = importe_cuenta_actual
    else:
        contador_pago_tajeta += 1

    importe_total_con_descuento = importe_total_con_descuento + importe_cuenta_actual

    acumulador_precio_unitario = acumulador_precio_unitario + precio_unitario

promedio_precio_unitario = acumulador_precio_unitario / 25

if contador_pago_efectivo > contador_pago_tajeta and contador_pago_efectivo > contador_pago_transferencia:
    forma_de_pago_mas_utilizada = "efectivo"
elif contador_pago_tajeta > contador_pago_transferencia:
    forma_de_pago_mas_utilizada = "tarjeta"
else:
    forma_de_pago_mas_utilizada = "transferencia"


print(f'''
"1. El importe total bruto sin descuentos es:" {importe_total_bruto}
"2. El importe total con descuento :" {importe_total_con_descuento}
"3. La venta más cara hecha con tarjeta fue:" {venta_maxima_tarjeta}
"4. El promedio del precio unitario es:" {promedio_precio_unitario}
"5. La forma de pago más utilizada es:" {forma_de_pago_mas_utilizada}
''')