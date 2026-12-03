"""
EJERCICIO 42: LEY DE OHM
Crea una función que calcule el valor del parámetro perdido
correspondiente a la ley de Ohm.
 - Enviaremos a la función 2 de los 3 parámetros (V, R, I), y retornará
   el valor del tercero (redondeado a 2 decimales).
  - Si los parámetros son incorrectos o insuficientes, la función retornará
   la cadena de texto "Invalid values".
"""

def ley_ohm(V=None, R=None, I=None):

    # En el try except se comprueba que no se produzca un error de división por cero, en cuyo caso se retorna "Invalid values"

    # Compruebo que el parámetro que falta es la intensidad y calculo su valor mediante la fórmula I = V / R
    if V is not None and R is not None and I is None:
        try:
            I = V / R
            return round(I, 2)
        except ZeroDivisionError:
            return "Invalid values"

    # Compruebo que el parámetro que falta es la resistencia y calculo su valor mediante la fórmula R = V / I
    elif V is not None and I is not None and R is None:
        try:
            R = V / I
            return round(R, 2)
        except ZeroDivisionError:
            return "Invalid values"

    # Compruebo que el parámetro que falta es el voltaje y calculo su valor mediante la fórmula V = R * I
    elif R is not None and I is not None and V is None:
        # Calculate voltage (V)
        V = R * I
        return round(V, 2)

    # Si los parámetros son incorrectos o insuficientes, retorno "Invalid values"
    else:
        return "Invalid values"

print(ley_ohm(V=10, R=2))  # Should return 5.0 (I)
print(ley_ohm(V=10, I=2))  # Should return 5.0 (R)
print(ley_ohm(R=2, I=5))   # Should return 10.0 (V)