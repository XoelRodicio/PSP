import threading
import time
import random

class Cajero:
    def __init__(self, nombre, disponibles):
        self.nombre = nombre
        self.localidades = {"disponibles": disponibles, "vendidas": 0}
        self.lock = threading.Lock()

    def cerrar_ventas(self):

    def retirarEntrada(self):

    def mostrarLocalidades(self):


class Terminal(threading.Thread):
    def __init__(self, cajero, nombre):
        super().__init__()
        self.cajero = cajero
        self.nombre = nombre

    def run():

if __name__ == "__main__":
    cajero_principal = Cajero("Cajero", 500, 2.0)

    t1 = Terminal(cajero_principal, "Terminal 1")
    t2 = Terminal(cajero_principal, "Terminal 2")
    t3 = Terminal(cajero_principal, "Terminal 3")

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()
    
