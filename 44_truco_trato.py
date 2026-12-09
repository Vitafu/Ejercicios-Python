"""
EJERCICIO 44: TRUCO O TRATO
Este es un reto especial por Halloween.
Deberemos crear un programa al que le indiquemos si queremos realizar "Truco
o Trato" y un listado (array) de personas con las siguientes propiedades:
 - Nombre de la niña o niño
 - Edad
 - Altura en centímetros

Si las personas han pedido truco, el programa retornará sustos (aleatorios)
siguiendo estos criterios:
 - Un susto por cada 2 letras del nombre por persona
 - Dos sustos por cada edad que sea un número par
 - Tres sustos por cada 100 cm de altura entre todas las personas
 - Sustos: 🎃 👻 💀 🕷 🕸 🦇

Si las personas han pedido trato, el programa retornará dulces (aleatorios)
siguiendo estos criterios:
 - Un dulce por cada letra de nombre
 - Un dulce por cada 3 años cumplidos hasta un máximo de 10 años por persona
 - Dos dulces por cada 50 cm de altura hasta un máximo de 150 cm por persona
 - Dulces: 🍰 🍬 🍡 🍭 🍪 🍫 🧁 🍩
 - En caso contrario retornará un error.
"""

def truco_o_trato(tipo, personas):
    import random

    sustos = ['🎃', '👻', '💀', '🕷', '🕸', '🦇']
    dulces = ['🍰', '🍬', '🍡', '🍭', '🍪', '🍫', '🧁', '🍩']

    if tipo == "truco":
        total_sustos = 0
        for persona in personas:
            nombre = persona['nombre']
            edad = persona['edad']
            altura = persona['altura']

            # Sustos por nombre
            total_sustos += len(nombre) // 2

            # Sustos por edad par
            if edad % 2 == 0:
                total_sustos += 2

            # Sustos por altura
            total_sustos += (altura // 100) * 3

        return [random.choice(sustos) for _ in range(total_sustos)]

    elif tipo == "trato":
        total_dulces = 0
        for persona in personas:
            nombre = persona['nombre']
            edad = persona['edad']
            altura = persona['altura']

            # Dulces por nombre
            total_dulces += len(nombre)

            # Dulces por edad (máximo 10 años)
            total_dulces += min(edad // 3, 10)

            # Dulces por altura (máximo 150 cm)
            total_dulces += min((altura // 50) * 2, (150 // 50) * 2)

        return [random.choice(dulces) for _ in range(total_dulces)]

    else:
        return "Error: Tipo debe ser 'truco' o 'trato'."

print(truco_o_trato("truco", [{"nombre": "Ana", "edad": 8, "altura": 120},
    {"nombre": "Luis", "edad": 7, "altura": 130}]))
print(truco_o_trato("trato", [{"nombre": "Maria", "edad": 19, "altura": 190},
    {"nombre": "Victor", "edad": 21, "altura": 160}]))