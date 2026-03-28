"""
Ejercicio 1: Selección de Actividades con sorted() de Python

Respuestas a los blancos:
  (1) fin
  (2) 2   → x[2] es el tiempo de fin en la tupla (nombre, inicio, fin)
  (3) inicio >= fin_actual
  (4) fin

Análisis de complejidad:
  - sorted() usa Timsort: O(n log n) en el peor y caso promedio,
    O(n) en el mejor caso (ya ordenado). Es estable.
  - El bucle for es O(n).
  - Complejidad total: O(n log n)
"""

def seleccion_actividades(actividades):
    # Ordenar por tiempo de FIN (1) ascendente
    ordenadas = sorted(actividades, key=lambda x: x[2])  # (2)

    seleccionadas = []
    fin_actual = 0

    for nombre, inicio, fin in ordenadas:
        if inicio >= fin_actual:          # (3)
            seleccionadas.append(nombre)
            fin_actual = fin              # (4)

    return seleccionadas


actividades = [
    ("A", 1, 4), ("B", 3, 5), ("C", 0, 6),
    ("D", 5, 7), ("E", 3, 8), ("F", 6, 10), ("G", 8, 11),
]

resultado = seleccion_actividades(actividades)
print("Actividades seleccionadas:", resultado)
# Esperado: ['A', 'D', 'G']  →  A(1-4), D(5-7), G(8-11)
