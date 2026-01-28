import threading

contador = 0

def incrementar():
    global contador
    for _ in range(100000):
        contador += 1

hilos = []
for i in range(2):
    h = threading.Thread(target=incrementar)
    hilos.append(h)
    h.start()

for h in hilos:
    h.join()

print("Valor final del contador:", contador)

#Resultado esperado incorrecto → condición de carrera
#Perfecto para explicar problemas de concurrencia.
