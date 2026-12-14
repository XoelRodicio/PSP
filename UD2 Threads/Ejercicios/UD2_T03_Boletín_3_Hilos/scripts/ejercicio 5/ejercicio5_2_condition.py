import threading
import time
import random
from collections import deque

CAPACIDAD = 5
buffer_compartido = deque(maxlen=CAPACIDAD)

lock_compartido = threading.Lock() 

conditionProductor = threading.Condition(lock_compartido)
conditionConsumidor = threading.Condition(lock_compartido)

SENTINEL = False

def productor():
    for elemento in range(1, 11):
        with conditionProductor: 
            while len(buffer_compartido) == CAPACIDAD:
                print(f"[Prod] Buffer lleno ({CAPACIDAD}/{CAPACIDAD}). Esperando espacio...")
                conditionProductor.wait()
                
            buffer_compartido.append(elemento)
            print(f"[Prod] Producido: {elemento}. | Tamaño: {len(buffer_compartido)}")
            
            conditionConsumidor.notify() 

    buffer_compartido.append(SENTINEL)
    buffer_compartido.append(SENTINEL)

def consumidor():
    while True:
        time.sleep(random.uniform(0.5, 1.5))

        with conditionConsumidor:
            while len(buffer_compartido) < 2:
                print(f"[Cons] Buffer vacío. Esperando datos...")
                conditionConsumidor.wait()
            
            elemento1 = buffer_compartido.popleft()
            elemento2 = buffer_compartido.popleft()

            if elemento1 == SENTINEL and elemento2 == SENTINEL:
                break

            print(f"[Cons] Consumido: {elemento1} y {elemento2}. | Tamaño: {len(buffer_compartido)}")
            
            conditionProductor.notify_all() 

if __name__ == "__main__":
    prod = threading.Thread(target=productor, name="Productor")
    cons = threading.Thread(target=consumidor, name="Consumidor")

    prod.start()
    cons.start()
    
    prod.join()
    cons.join()

