import threading
import time

semaforo = threading.Semaphore(2)

def recurso(nombre):
    print(f"{nombre} esperando acceso")
    semaforo.acquire()
    print(f"{nombre} usando recurso")
    time.sleep(2)
    semaforo.release()
    print(f"{nombre} liberó recurso")

for i in range(5):
    threading.Thread(target=recurso, args=(f"Hilo-{i}",)).start()


#	Control de acceso a recursos limitados
#	•	Diferencia mutex vs semáforo