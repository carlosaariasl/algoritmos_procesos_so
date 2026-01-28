import threading

contador = 0
lock = threading.Lock()

def incrementar_seguro():
    global contador
    for _ in range(100000):
        with lock:
            contador += 1

hilos = []
for i in range(2):
    h = threading.Thread(target=incrementar_seguro)
    hilos.append(h)
    h.start()

for h in hilos:
    h.join()

print("Valor final del contador:", contador)


#	•	Región crítica
#	•	Mutex
#	•	Exclusión mutua