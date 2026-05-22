contador_jugadores = 0
contador_elite_cortado = 0
contador_elite_liftado = 0
contador_elite_plano_edad = 0
contador_elite_plano = 0
contador_experto = 0
contador_avanzado = 0
suma_edad_avanzado = 0

flag = True

while flag == True:
    nombre_jugador = input("Ingrese el nombre del jugador: ")
    edad_jugador = int(input("Ingrese la edad del jugador: "))
    while edad_jugador < 0:
        edad_jugador = int(input("Re-ingrese la edad del jugador: "))

    puntos_jugador = int(input("Ingrese la cantidad de puntos del jugador: "))
    while puntos_jugador < 0 or puntos_jugador > 60:
        puntos_jugador = int(input("Re-ingrese la cantidad de puntos del jugador: "))

    partidos_ganados = int(input("Ingrese el número de partidos ganados por el jugador: "))
    while partidos_ganados < 0 or partidos_ganados > 35:
        partidos_ganados = int(input("Re-ingrese el número de partidos ganados por el jugador: "))

    tipo_saque = input("Ingrese el tipo de saque del jugador (plano, liftado, cortado): ")
    while tipo_saque != "plano" and tipo_saque != "liftado" and tipo_saque != "cortado":
        tipo_saque = input("Re-ingrese el tipo de saque del jugador (plano, liftado, cortado): ")

    categoria = input("Ingrese la categoría del jugador (elite, experto, avanzado): ")
    while categoria != "elite" and categoria != "experto" and categoria != "avanzado":
        categoria = input("Re-ingrese la categoría del jugador (elite, experto, avanzado): ")

    contador_jugadores += 1

    if categoria == "elite":
        if tipo_saque == "cortado":
            contador_elite_cortado += 1
        elif tipo_saque == "liftado":
            contador_elite_liftado += 1
        if edad_jugador >= 19 and edad_jugador <= 25:
            contador_elite_plano_edad += 1
        else:
            contador_elite_plano += 1

    if categoria == "experto":
        contador_experto += 1

    if categoria == "avanzado":
        suma_edad_avanzado += edad_jugador
        contador_avanzado += 1

    if puntos_jugador > 50 and ((edad_jugador < menor_edad_50_puntos
    or menor_edad_50_puntos == -1) or contador_jugadores == 1):
        menor_edad_50_puntos = edad_jugador
        nombre_menor_50_puntos = nombre_jugador
        categoria_menor_50_puntos = categoria

    ingresa_otro = input("¿Desea ingresar otro jugador? (si/no): ")
    if ingresa_otro != "si":
        flag = False

porcentaje_experto = (contador_experto * 100) / contador_jugadores
promedio_edad_avanzado = suma_edad_avanzado / contador_avanzado
contador_elite_plano = contador_elite_plano_edad + contador_elite_plano

if (contador_elite_cortado > contador_elite_liftado and
contador_elite_cortado > contador_elite_plano):
    tipo_saque_mas_usado_elite = "cortado"
elif contador_elite_liftado > contador_elite_plano:
    tipo_saque_mas_usado_elite = "liftado"
else:
    tipo_saque_mas_usado_elite = "plano"

print(f'''
1. la cantidad de jugadores elite con saque "plano" entre 19 y 25 es: {contador_elite_plano_edad}
2. El nombre del jugador de menor edad con más de 50 puntos es: {nombre_menor_50_puntos}
y su categoria es: {categoria_menor_50_puntos}
3. El porcentaje de jugadores expertos es: {porcentaje_experto}%
4. El promedio de edad de los jugadores avanzados es: {promedio_edad_avanzado}
5. El tipo de saque más usado por los jugadores elite es: {tipo_saque_mas_usado_elite}
''')