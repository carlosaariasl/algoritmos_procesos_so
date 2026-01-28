import time
from collections import deque

procesos = deque([
    {"id": "P1", "tiempo": 4},
    {"id": "P2", "tiempo": 3},
    {"id": "P3", "tiempo": 5}
])

quantum = 1

while procesos:
    p = procesos.popleft()
    print(f"Ejecutando {p['id']}")
    time.sleep(0.5)
    p["tiempo"] -= quantum

    if p["tiempo"] > 0:
        procesos.append(p)
    else:
        print(f"{p['id']} terminado")


#	•	Planificación
#	•	Quantum
#	•	Sistemas interactivos
#