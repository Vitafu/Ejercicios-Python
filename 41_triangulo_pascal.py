"""
EJERCICIO 41: TRIÁNGULO DE PASCAL
Crea una función que sea capaz de dibujar el "Triángulo de Pascal"
indicándole únicamente el tamaño del lado.

 - Aquí puedes ver rápidamente cómo se calcula el triángulo:
   https://commons.wikimedia.org/wiki/File:PascalTriangleAnimated2.gif
"""

def triangulo_pascal(n):
    # Inicializamos el triángulo como una lista de listas
    triangulo = []

    for i in range(n):
        # Creamos una nueva fila
        fila = [1]  # El primer elemento de cada fila es 1

        # Calculamos los elementos intermedios de la fila
        for j in range(1, i):
            fila.append(triangulo[i - 1][j - 1] + triangulo[i - 1][j])

        # El último elemento de cada fila es 1
        if i > 0:
            fila.append(1)

        # Añadimos la fila al triángulo
        triangulo.append(fila)

    return triangulo

print(triangulo_pascal(7))