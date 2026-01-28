from multiprocessing import Process, Queue

def productor(q):
    for i in range(5):
        q.put(i)
        print(f"Produciendo {i}")

def consumidor(q):
    while not q.empty():
        item = q.get()
        print(f"Consumiendo {item}")

if __name__ == "__main__":
    q = Queue()

    p1 = Process(target=productor, args=(q,))
    p2 = Process(target=consumidor, args=(q,))

    p1.start()
    p1.join()

    p2.start()
    p2.join()

    
#	•	Paso de mensajes
#	•	IPC
#	•	Productor–Consumidor