import listas_personas

def listar_datos_mexico():
    for i in range(len(listas_personas.country)):
        if listas_personas.country[i] == "Mexico":
            print(f'''
            Nombre:  {listas_personas.nombres[i]}
            Telefono: {listas_personas.telefonos[i]}
            Mail: {listas_personas.mails[i]}
            Direccion: {listas_personas.address[i]}
            Codigo Postal: {listas_personas.postalZip[i]}
            Region: {listas_personas.region[i]}
            Pais: {listas_personas.country[i]}
            Edad: {listas_personas.edades[i]}
            ''')

def listar_datos_brazil():
    for i in range(len(listas_personas.country)):
        if listas_personas.country[i] == "Brazil":
            print(f'''
            Nombre:  {listas_personas.nombres[i]}
            Telefono: {listas_personas.telefonos[i]}
            Mail: {listas_personas.mails[i]}
            ''')

def listar_menores():
    for i in range(len(listas_personas.edades)):
        if i == 0 or listas_personas.edades[i] < edad_minima:
            edad_minima = listas_personas.edades[i]

    for i in range(len(listas_personas.edades)):
            print(f'''
            Nombre:  {listas_personas.nombres[i]}
            Telefono: {listas_personas.telefonos[i]}
            Mail: {listas_personas.mails[i]}
            Direccion: {listas_personas.address[i]}
            Codigo Postal: {listas_personas.postalZip[i]}
            Region: {listas_personas.region[i]}
            Pais: {listas_personas.country[i]}
            Edad: {listas_personas.edades[i]}
            ''')

def promediar(lista: list) -> float:
    suma = 0
    for i in lista:
        suma += i
    return suma / len(lista)

def listar_mayores_brazil() -> list:
    for i in range(len(listas_personas.edades)):
        if i == 0 or(listas_personas.country[i] == "Brazil"
        and listas_personas.edades[i] > edad_maxima):   
            edad_maxima = listas_personas.edades[i]

    for i in range(len(listas_personas.edades)):
        if listas_personas.edades[i] == edad_maxima:
            print(f'''
            Nombre:  {listas_personas.nombres[i]}
            Telefono: {listas_personas.telefonos[i]}
            Mail: {listas_personas.mails[i]}
            Direccion: {listas_personas.address[i]}
            Codigo Postal: {listas_personas.postalZip[i]}
            Region: {listas_personas.region[i]}
            Pais: {listas_personas.country[i]}
            Edad: {listas_personas.edades[i]}
            ''')

def listar_datos_mx_br():
    for i in range(len(listas_personas.country)):
        if (listas_personas.country[i] == "Mexico" or 
        listas_personas.country[i] == "Brazil") and (
        listas_personas.postalZip[i] > 8000):
            print(f'''
            Nombre:  {listas_personas.nombres[i]}
            Telefono: {listas_personas.telefonos[i]}
            Mail: {listas_personas.mails[i]}
            Direccion: {listas_personas.address[i]}
            Codigo Postal: {listas_personas.postalZip[i]}
            Region: {listas_personas.region[i]}
            Pais: {listas_personas.country[i]}
            Edad: {listas_personas.edades[i]}
            ''')

def listar_italianos_mayores_40():
    for i in range(len(listas_personas.country)):
        if listas_personas.country[i] == "Italy" and listas_personas.edades[i] > 40:
            print(f'''
            Nombre:  {listas_personas.nombres[i]}
            Telefono: {listas_personas.telefonos[i]}
            Mail: {listas_personas.mails[i]}
            Direccion: {listas_personas.address[i]}
            Codigo Postal: {listas_personas.postalZip[i]}
            Region: {listas_personas.region[i]}
            Pais: {listas_personas.country[i]}
            Edad: {listas_personas.edades[i]}
            ''')

