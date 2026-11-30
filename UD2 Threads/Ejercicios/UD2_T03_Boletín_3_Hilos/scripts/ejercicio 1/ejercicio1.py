import threading
import time

class MiHilo(threading.Thread):
    saldo_actual = 2000
    lock = threading.Lock()

    def __init__(self, cantidad, nombre):
        super().__init__(target=self.retirar)
        self.cantidad = cantidad
        self.nombre = nombre

    def retirar(self):
        print(f"{self.nombre} está intentando sacar {self.cantidad}€")

        with MiHilo.lock:
            if self.cantidad <= MiHilo.saldo_actual:
                time.sleep(0.1) 
                MiHilo.saldo_actual -= self.cantidad
                print(f"{self.nombre} sacó {self.cantidad}€ | Saldo restante: {MiHilo.saldo_actual}€")
            else:
                print(f"{self.nombre}: Saldo insuficiente para retirar {self.cantidad}€")

if __name__ == "__main__":
    hilos = []

    for _ in range(5):
        hilos.append(MiHilo(300, "Yo"))
        hilos.append(MiHilo(100, "Tu"))

    for h in hilos:
        h.start()

    for h in hilos:
        h.join()

    print(f"\nSALDO FINAL: {MiHilo.saldo_actual}€")
