import threading
import time

def tarea_hilo(nombre):
    print(f"Hilo {nombre} iniciado")
    time.sleep(2)
    print(f"Hilo {nombre} terminado")

h1 = threading.Thread(target=tarea_hilo, args=("1",))
h2 = threading.Thread(target=tarea_hilo, args=("2",))

h1.start()
h2.start()

h1.join()
h2.join()

print("Programa principal terminado")

#	•	Comparten memoria
#	•	Más livianos que procesos
#	•	Uso típico: I/O, servidores, interfaces