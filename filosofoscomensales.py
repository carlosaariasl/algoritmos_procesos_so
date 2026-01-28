import threading
import time

tenedores = [threading.Lock() for _ in range(5)]

def filosofo(i):
    while True:
        print(f"Filósofo {i} pensando")
        time.sleep(1)

        with tenedores[i]:
            with tenedores[(i+1)%5]:
                print(f"Filósofo {i} comiendo")
                time.sleep(1)

for i in range(5):
    threading.Thread(target=filosofo, args=(i,), daemon=True).start()

time.sleep(10)

#	•	Deadlock
#	•	Recursos compartidos
#	•	Soluciones posibles