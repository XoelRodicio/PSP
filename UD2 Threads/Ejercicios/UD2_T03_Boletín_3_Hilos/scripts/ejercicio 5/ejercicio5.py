import threading
import time
import random
from collections import deque

CAPACIDAD = 5
buffer_compartido = deque(maxlen=CAPACIDAD)

lock_buffer = threading.Lock() 

condicion = threading.Condition(lock_buffer) 

SENTINEL = False

def productor():
    for i in range(1, 11):
        time.sleep(random.uniform(0.1, 0.5))
        elemento = f"Dato_{i}"
        
        with condicion: 
            while len(buffer_compartido) == CAPACIDAD:
                print(f"[Prod] Buffer lleno ({CAPACIDAD}/{CAPACIDAD}). Esperando espacio...")
                condicion.wait()
                
            buffer_compartido.append(elemento)
            print(f"[Prod] Producido: {elemento}. | Tamaño: {len(buffer_compartido)}")
            
            condicion.notify_all() 

    buffer_compartido.append(SENTINEL)
    buffer_compartido.append(SENTINEL)

def consumidor():
    while True:
        time.sleep(random.uniform(0.5, 1.5))

        with condicion:
            while len(buffer_compartido) < 2:
                print(f"[Cons] Buffer vacío. Esperando datos...")
                condicion.wait()
            
            elemento1 = buffer_compartido.popleft()
            elemento2 = buffer_compartido.popleft()

            if elemento1 == SENTINEL and elemento2 == SENTINEL:
                break

            print(f"[Cons] Consumido: {elemento1} y {elemento2}. | Tamaño: {len(buffer_compartido)}")
            
            condicion.notify_all() 

if __name__ == "__main__":
    prod = threading.Thread(target=productor, name="Productor")
    cons = threading.Thread(target=consumidor, name="Consumidor")

    prod.start()
    cons.start()
    
    prod.join()
    cons.join()

