import threading
import time
import random

stock = 50
lock_stock = threading.Lock()
condicion_stock = threading.Condition(lock_stock)
evento_cierre = threading.Event()

def reabastecedor():
    global stock
    while not evento_cierre.is_set():
        time.sleep(random.uniform(0.5, 1.5))
        with condicion_stock:
            if stock <= 10:
                stock = stock + 10
                print("[REABASTECEDOR]: repongo 10. Stock actual: " + str(stock))
                condicion_stock.notify()

def vendedor():
    global stock
    while not evento_cierre.is_set():
        time.sleep(random.uniform(0.5, 1.5))
        with condicion_stock:
            while stock < 15 and not evento_cierre.is_set():
                print("[VENDEDOR]: no hay suficiente stock (" + str(stock) + "). Esperando...")
                condicion_stock.wait()
            
            if evento_cierre.is_set():
                break
                
            stock = stock - 15
            print("[VENDEDOR]: vendo 15 unidades. Stock restante: " + str(stock))

def jefe():
    print("[JEFE]: empieza la jornada.")
    time.sleep(7)
    print("[JEFE]: fin del dia, cerrando el sistema.")
    evento_cierre.set()
    with condicion_stock:
        condicion_stock.notify()

if __name__ == "__main__":
    h1 = threading.Thread(target=reabastecedor)
    h2 = threading.Thread(target=vendedor)
    h3 = threading.Thread(target=jefe)

    h1.start()
    h2.start()
    h3.start()

    h1.join()
    h2.join()
    h3.join()
    print("[MAIN]: Sistema cerrado. Stock final: " + str(stock))
