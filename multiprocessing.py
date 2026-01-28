from multiprocessing import Process
import os
import time

def tarea_proceso(nombre):
    print(f"Proceso {nombre}")
    print(f"PID: {os.getpid()} | PPID: {os.getppid()}")
    time.sleep(2)
    print(f"Proceso {nombre} terminado")

if __name__ == "__main__":
    p1 = Process(target=tarea_proceso, args=("A",))
    p2 = Process(target=tarea_proceso, args=("B",))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Proceso principal finalizado")

#	•	Jerarquía de procesos (PID / PPID)
#	•	Creación (start)
#	•	Terminación (join)
#	•	Procesos independientes (memoria separada)