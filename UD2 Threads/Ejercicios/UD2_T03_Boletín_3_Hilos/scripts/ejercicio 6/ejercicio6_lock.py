import threading
import time
import random
import queue

contador = 0
lock = threading.Lock()

cola_segura = queue.Queue(50) 

def productor_queue():
    for i in range(1, 51):
        time.sleep(random.uniform(0.1, 0.5)) 
        elemento = f"Tarea_{i}"
        
        cola_segura.put(elemento)
        print(f"[Productor Q]  Producido: {elemento}. Tamaño actual: {cola_segura.qsize()}")
        

def consumidor_queue(id_cons):
    global contador
    while True:
        with lock:
            if contador == 50:
                print(f"No quedan elementos por consumir. Terminé {id_cons}")
                break
            elemento = cola_segura.get()
            print(f"[Consumidor {id_cons}] Procesando: {elemento}")
            contador += 1
            
if __name__ == "__main__":
    h_prod = threading.Thread(target=productor_queue, name="Prod")
    
    h_prod.start()

    trabajadores = [] 

    for i in range(1, 4):
        t = threading.Thread(target=consumidor_queue, args=(i,))
        t.start()
        trabajadores.append(t)

    for t in trabajadores:
        t.join()

