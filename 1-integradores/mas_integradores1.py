total_bruto = 0
total_descuentos = 0
contador_pacientes = 0
cantidad_urgencia = 0
cantidad_control = 0
cantidad_cirugia = 0
acumulador_dias_urgencia = 0
acumulador_dias_control = 0
acumulador_dias_cirugia = 0
contador_efectivo = 0
contador_tarjeta = 0
contador_transferencia = 0
contador_pacientes_mas_10_dias = 0
acumulador_costo_por_dia = 0


flag = True
while flag == True:
    nombre = input("Ingrese el nombre del paciente: ")
    edad = int(input("Ingrese la edad del paciente (entre 0 y 100): "))
    while edad < 0 or edad > 100:
        edad = int(input("Ingrese la edad del paciente (entre 0 y 100): "))
    
    tipo_atencion = input("Ingrese el tipo de atención (urgencia, control, cirugía): ")
    while tipo_atencion != "urgencia" and tipo_atencion != "control" and tipo_atencion != "cirugía":
        tipo_atencion = input("Ingrese el tipo de atención (urgencia, control, cirugía): ")
    
    dias_internado = int(input("Ingrese la cantidad de días internado (entre 1 y 60): "))
    while dias_internado < 1 or dias_internado > 60:
        dias_internado = int(input("Ingrese la cantidad de días internado (entre 1 y 60): "))
    
    costo_por_dia = float(input("Ingrese el costo por día (mayor a 0): "))
    while costo_por_dia <= 0:
        costo_por_dia = float(input("Ingrese el costo por día (mayor a 0): "))
    
    sexo = input("Ingrese el sexo del paciente (F, M, NB): ")
    while sexo != "F" and sexo != "M" and sexo != "NB":
        sexo = input("Ingrese el sexo del paciente (F, M, NB): ")
    
    obra_social = input("¿El paciente tiene obra social? (sí/no): ")
    while obra_social != "sí" and obra_social != "no":
        obra_social = input("¿El paciente tiene obra social? (sí/no): ")
    
    forma_pago = input("Ingrese la forma de pago (efectivo, tarjeta, transferencia): ")
    while forma_pago != "efectivo" and forma_pago != "tarjeta" and forma_pago != "transferencia":
        forma_pago = input("Ingrese la forma de pago (efectivo, tarjeta, transferencia): ")

    contador_pacientes += 1

    costo_paciente = dias_internado * costo_por_dia
    total_bruto += costo_paciente

    if obra_social == "sí":
        costo_paciente = costo_paciente * 0.8

    if dias_internado > 500:
        costo_paciente = costo_paciente * 0.9

    total_descuentos += costo_paciente

    if tipo_atencion == "urgencia":
        cantidad_urgencia += 1
        acumulador_dias_urgencia += dias_internado
    elif tipo_atencion == "control":
        cantidad_control += 1
        acumulador_dias_control += dias_internado
    else:
        cantidad_cirugia += 1
        acumulador_dias_cirugia += dias_internado

    if (acumulador_dias_urgencia >= acumulador_dias_control and
    acumulador_dias_urgencia >= acumulador_dias_cirugia):
        tipo_atencion_mayor_dias = "urgencia"
    elif acumulador_dias_control >= acumulador_dias_cirugia:
        tipo_atencion_mayor_dias = "control"
    else:
        tipo_atencion_mayor_dias = "cirugía"

    if contador_pacientes == 1 or costo_paciente > costo_maximo:
        costo_maximo = costo_paciente
        nombre_maximo = nombre

    acumulador_costo_por_dia += costo_por_dia
    promedio_costo_dia = acumulador_costo_por_dia / contador_pacientes

    if forma_pago == "efectivo":
        contador_efectivo += 1
    elif forma_pago == "tarjeta":
        contador_tarjeta += 1
    else:
        contador_transferencia += 1
    
    if (contador_efectivo >= contador_tarjeta and 
    contador_efectivo >= contador_transferencia):
        forma_pago_mas_utilizada = "efectivo"
    elif contador_tarjeta >= contador_transferencia:
        forma_pago_mas_utilizada = "tarjeta"
    else:
        forma_pago_mas_utilizada = "transferencia"

    if dias_internado > 10:
        contador_pacientes_mas_10_dias += 1

    ingresa_otro = input("¿Desea ingresar otro paciente? (si/no): ")
    if ingresa_otro != "si":
        flag = False

print(f'''
a. Total bruto recaudado por internaciones: ${total_bruto}
Total final con descuentos aplicados: ${total_descuentos}
b. Cantidad de pacientes por tipo de atención:
- Urgencia: {cantidad_urgencia}
- Control: {cantidad_control}
- Cirugía: {cantidad_cirugia}
c. El tipo de atención con mayor cantidad de días acumulados: {tipo_atencion_mayor_dias}
d. El nombre del paciente con mayor costo total de internación: {nombre_maximo}
e. El promedio de costo por día de todos los pacientes: ${promedio_costo_dia}
f. Qué forma de pago fue la más utilizada: {forma_pago_mas_utilizada}
g. Cuántos pacientes tienen más de 10 días de internación: {contador_pacientes_mas_10_dias}
''')


