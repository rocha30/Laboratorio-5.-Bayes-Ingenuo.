"""
Ejercicio 3: Mochila Fraccional con NumPy

Respuestas a los blancos:
  (1) valores   → ratios = valores / pesos
  (2) pesos
  (3) [::-1]    → invierte el argsort para orden descendente (mayor ratio primero)
  (4) min       → tomar la mayor fracción posible: min(1.0, cap_restante / pesos[i])
  (5) fraccion * pesos[i]   → reducir la capacidad usada

Análisis de complejidad:
  - np.argsort() usa Quicksort (introsort) por defecto: O(n log n).
    También soporta 'mergesort' (estable) y 'heapsort'.
  - Bucle for: O(n).
  - Complejidad total: O(n log n)
"""

import numpy as np

def mochila_fraccional(pesos, valores, capacidad):
    ratios = valores / pesos           # (1) valores  (2) pesos

    # Índices que ordenan ratios de mayor a menor
    orden = np.argsort(ratios)[::-1]   # (3) [::-1]

    valor_total  = 0.0
    cap_restante = capacidad

    for i in orden:
        if cap_restante <= 0:
            break

        # Tomar la mayor fracción posible del objeto i
        fraccion     = min(1.0, cap_restante / pesos[i])   # (4) min
        valor_total += fraccion * valores[i]
        cap_restante -= fraccion * pesos[i]                # (5)

    return valor_total


pesos  = np.array([2, 3, 5, 4])
valores = np.array([6, 5, 8, 9])
W = 8

print(f"Valor máximo: {mochila_fraccional(pesos, valores, W)}")
# Ratios: 3.0, 1.667, 1.6, 2.25  →  orden: ítem0(3.0), ítem3(2.25), ítem1(1.667), ítem2(1.6)
# ítem0: tomar 2kg  → +6.0,  cap=6
# ítem3: tomar 4kg  → +9.0,  cap=2
# ítem1: tomar 2/3  → +3.33, cap=0
# Total ≈ 18.33
