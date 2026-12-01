import threading
import time
import random

sem = threading.Semaphore(3) 

class Cliente(threading.Thread):

    def __init__(self, numero):
        super().__init__()
        self.__numero = numero

    def run(self):
        print(f"[Cliente {self.__numero}] espera cabina...")
        with sem:
            print(f"[Cliente {self.__numero}] entró en la cabina")
            time.sleep(random.uniform(0.5, 1.5))
            print(f"[Cliente {self.__numero}] salió de la cabina")

if __name__ == '__main__':

    clientes = []

    for i in range(1, 9):
        cliente = Cliente(i)
        clientes.append(cliente)
        cliente.start()

    for cliente in clientes:
        cliente.join()

    print("Todos los clientes entraron en la cabina")
