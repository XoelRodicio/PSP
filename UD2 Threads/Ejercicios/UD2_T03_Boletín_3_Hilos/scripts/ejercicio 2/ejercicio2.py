import threading
import time
import random

sem = threading.Semaphore(3) 

def tarea(cliente_id):
    print(f"[{cliente_id}] Esperando plaza...")
    with sem: 
        print(f"[Cliente: {cliente_id}] Ha entrado en el probador")
        time.sleep(random.uniform(0.5, 1.5))
        print(f"[Cliente: {cliente_id}] Sale del probador")

if __name__ == "__main__":
    hilos = [threading.Thread(target=tarea, args=(i,)) for i in range(1, 9)]
    for h in hilos: h.start()
    for h in hilos: h.join()
    print("Todos han pasado por los probadores")