"""
Ejercicio 2: Scheduling con Penalizaciones usando pandas

Respuestas a los blancos:
  (1) descendente
  (2) "penalizacion"
  (3) False   → ascending=False = orden descendente
  (4) deadline
  (5) 0       → range(deadline, 0, -1) recorre deadline, deadline-1, ..., 1

Análisis de complejidad:
  - sort_values() usa Timsort (vía pandas): O(n log n). Es estable.
  - Bucle externo: O(n) tareas.
  - Bucle interno: O(dmax) por tarea → O(n · dmax) en total.
  - Complejidad total: O(n log n + n · dmax)
"""

import pandas as pd

def scheduling_penalizaciones(df):
    # Ordenar por penalización de forma DESCENDENTE (1)
    df_ord = df.sort_values(by="penalizacion", ascending=False)  # (2) y (3)

    schedule = {}

    for _, fila in df_ord.iterrows():
        tarea    = fila["tarea"]
        deadline = fila["deadline"]

        asignado = False
        # Buscar el slot más tardío disponible <= deadline
        for s in range(deadline, 0, -1):   # (4) deadline, (5) 0
            if s not in schedule:
                schedule[s] = tarea
                asignado = True
                break

        if not asignado:
            print(f"Tarea {tarea} queda fuera del schedule")

    pen_total = df[~df["tarea"].isin(schedule.values())]["penalizacion"].sum()
    return schedule, pen_total


datos = {
    "tarea":        ["T1", "T2", "T3", "T4"],
    "deadline":     [2,    1,    2,    1],
    "penalizacion": [40,   50,   30,   20],
}

df = pd.DataFrame(datos)

schedule, pen = scheduling_penalizaciones(df)
print("Schedule:", schedule)
print("Penalización total:", pen)
# Orden greedy: T2(50)→slot1, T1(40)→slot2, T3(30)→sin slot, T4(20)→sin slot
# Penalización total = 30 + 20 = 50
