
# Ejercicios en Clase: Ordenamiento y Complejidad en Python

**Universidad del Valle de Guatemala**  
**Curso: Análisis y Diseño de Algoritmos**

---

## Ejercicio 1: Selección de Actividades con `sorted()` de Python

El siguiente código resuelve el problema de selección de actividades. Completa los blancos marcados con ___ para que el algoritmo funcione correctamente.

```python
def seleccion_actividades(actividades):
    # Ordenar por tiempo de ___ (1) ___ ascendente
    ordenadas = sorted(actividades, key=lambda x: x[___ (2) ___])

    seleccionadas = []
    fin_actual = 0

    for nombre, inicio, fin in ordenadas:
        if ___ (3) ___:
            seleccionadas.append(nombre)
            fin_actual = ___ (4) ___

    return seleccionadas


actividades = [
    ("A", 1, 4), ("B", 3, 5), ("C", 0, 6),
    ("D", 5, 7), ("E", 3, 8), ("F", 6, 10), ("G", 8, 11),
]

resultado = seleccion_actividades(actividades)
print("Actividades seleccionadas:", resultado)
```

1. Completa los cuatro blancos del código.  
2. Investiga qué algoritmo usa `sorted()` y su complejidad.  
3. Determina la complejidad total del algoritmo.

---

## Ejercicio 2: Scheduling con Penalizaciones usando pandas

```python
import pandas as pd

def scheduling_penalizaciones(df):
    # Ordenar por penalización de forma ___ (1) ___
    df_ord = df.sort_values(by=___ (2) ___, ascending=___ (3) ___)

    schedule = {}

    for _, fila in df_ord.iterrows():
        tarea = fila["tarea"]
        deadline = fila["deadline"]

        asignado = False
        # Buscar el slot más tardío disponible <= deadline
        for s in range(___ (4) ___, ___ (5) ___, -1):
            if s not in schedule:
                schedule[s] = tarea
                asignado = True
                break

        if not asignado:
            print(f"Tarea {tarea} queda fuera del schedule")

    pen_total = df[~df["tarea"].isin(schedule.values())]["penalizacion"].sum()
    return schedule, pen_total


datos = {
    "tarea": ["T1", "T2", "T3", "T4"],
    "deadline": [2, 1, 2, 1],
    "penalizacion": [40, 50, 30, 20],
}

df = pd.DataFrame(datos)

schedule, pen = scheduling_penalizaciones(df)
print("Schedule:", schedule)
print("Penalización total:", pen)
```

1. Completa los cinco blancos.  
2. Investiga `sort_values()` (algoritmo, complejidad y estabilidad).  
3. Analiza la complejidad total en función de `n` y `dmax`.

---

## Ejercicio 3: Mochila Fraccional con NumPy

```python
import numpy as np

def mochila_fraccional(pesos, valores, capacidad):
    ratios = ___ (1) ___ / ___ (2) ___

    # Índices que ordenan ratios de mayor a menor
    orden = np.argsort(ratios)[___ (3) ___]

    valor_total = 0.0
    cap_restante = capacidad

    for i in orden:
        if cap_restante <= 0:
            break

        # Tomar la mayor fracción posible del objeto i
        fraccion = ___ (4) ___ (1.0, cap_restante / pesos[i])
        valor_total += fraccion * valores[i]
        cap_restante -= ___ (5) ___

    return valor_total


pesos = np.array([2, 3, 5, 4])
valores = np.array([6, 5, 8, 9])
W = 8

print(f"Valor máximo: {mochila_fraccional(pesos, valores, W)}")
```

1. Completa los cinco blancos.  
2. Investiga `np.argsort()` (algoritmo y complejidad).  
3. Determina la complejidad total del algoritmo.
