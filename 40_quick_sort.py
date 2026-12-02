"""
EJERCICIO 40: TOP ALGORITMOS: QUICK SORT   
Implementa uno de los algoritmos de ordenación más famosos:
el "Quick Sort", creado por C.A.R. Hoare.
 - Entender el funcionamiento de los algoritmos más utilizados de la historia
   Nos ayuda a mejorar nuestro conocimiento sobre ingeniería de software.
   Dedícale tiempo a entenderlo, no únicamente a copiar su implementación.
 - Esta es una nueva serie de retos llamada "TOP ALGORITMOS",
   donde trabajaremos y entenderemos los más famosos de la historia.
"""

# Llamamos a la función quick_sort con una lista de números desordenados
def quick_sort(arr):

    # Si la lista tiene 0 o 1 elementos, ya está ordenada, así que la devolvemos tal cual
    if len(arr) <= 1:
        return arr

    # Si la lista tiene más de un elemento, elegimos un pivote y dividimos la lista en tres partes:
    else:
        # Elegimos el elemento del medio como pivote. Si es impar, elegimos el elemento central. 
        # Si es par, elegimos el elemento de la izquierda del centro.
        pivot = arr[len(arr) // 2]  
        left = [x for x in arr if x < pivot]  # Estos elementos son menores que el pivote
        middle = [x for x in arr if x == pivot]  # Estos elementos son iguales al pivote
        right = [x for x in arr if x > pivot]  # Estos elementos son mayores que el pivote
        return quick_sort(left) + middle + quick_sort(right)  # Ordenamos recursivamente y combinamos

print(quick_sort([3, 6, 8, 10, 1, 2, 1]))  # Output: [1, 1, 2, 3, 6, 8, 10]