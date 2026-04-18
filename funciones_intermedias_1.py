matriz = [ [10, 15, 20], [3, 7, 14] ]
matriz[1][0] = 6
print(matriz)

cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]
cantantes[1]["nombre"] = "Enrique Martin Morales"
print(cantantes)

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}
ciudades["México"][2] = "Monterrey"
print(ciudades)

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]
coordenadas[0]["latitud"] =  9.9355431
print(coordenadas)

cantantes2 = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

def iterarDiccionario(cantantes2):
    for cantante in cantantes2:
        print(f'nombre - {cantante["nombre"]}, país - {cantante["pais"]}')
iterarDiccionario(cantantes2)

def iterarDiccionario2(llave,lista):
    for cantante in lista:
        print(cantante[llave])
iterarDiccionario2("nombre", cantantes2)

costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

def imprimirInformacion(costa_rica):
    for llave in costa_rica:
        print(f'{len(costa_rica[llave])} {llave.upper()}')
        for valor in costa_rica[llave]:
            print(valor)
imprimirInformacion(costa_rica)

