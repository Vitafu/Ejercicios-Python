"""
EJERCICIO 43: CONVERSOR TEMPERATURA
Crea una función que transforme grados Celsius en Fahrenheit
y viceversa.
 - Para que un dato de entrada sea correcto debe poseer un símbolo "°"
   y su unidad ("C" o "F").
 - En caso contrario retornará un error.
"""

def conversor_temperatura(temperatura):

    # Validamos que la entrada sea una cadena de texto y tenga el formato correcto
    if not isinstance(temperatura, str):
        return "Error: La temperatura debe ser una cadena de texto."

    # Comprobamos que la temperatura tenga al menos 3 caracteres y que el último carácter sea 'C' o 'F', y el penúltimo sea '°'
    if len(temperatura) < 3 or temperatura[-1] not in ['C', 'F'] or temperatura[-2] != '°':
        return "Error: Formato de temperatura incorrecto. Debe incluir '°' y la unidad ('C' o 'F')."

    # Extraemos el valor numérico de la temperatura y lo convertimos a float
    try:
        valor = float(temperatura[:-2])
    except ValueError:
        return "Error: El valor de la temperatura no es un número válido."
    
    unidad = temperatura[-1]

    # Convertir la temperatura según la unidad indicada
    if unidad == 'C':
        # Convertir de Celsius a Fahrenheit
        fahrenheit = (valor * 9/5) + 32
        return f"{fahrenheit}°F"
    elif unidad == 'F':
        # Convertir de Fahrenheit a Celsius
        celsius = (valor - 32) * 5/9
        return f"{celsius}°C"
    else:
        return "Error: Unidad desconocida. Use 'C' para Celsius o 'F' para Fahrenheit."

print(conversor_temperatura("100°C"))  # Debería retornar "212.0°F"
print(conversor_temperatura("212°F"))  # Debería retornar "100.0°C"