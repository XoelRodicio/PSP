import threading
import time

barrera = threading.Barrier(4)
orden = threading.Event()

def reporte(nombre):
    print(nombre + " enviando reporte despues de los 10 segundos...")
    try:
        barrera.wait()
    except:
        pass
    print(nombre + " listo para disparar")

def satelite(nombre):
    print("Iniciando " + nombre)
    orden.wait()
    
    t = threading.Timer(10.0, reporte, [nombre])
    t.start()

if __name__ == "__main__":
    s1 = threading.Thread(target=satelite, args=("Sat-A",))
    s2 = threading.Thread(target=satelite, args=("Sat-B",))
    s3 = threading.Thread(target=satelite, args=("Sat-C",))

    s1.start()
    s2.start()
    s3.start()

    time.sleep(1)
    print("[MAIN]: Dando la orden de rastreo...")
    orden.set()

    print("[MAIN]: Esperando a que pasen 10 seg y lleguen los 3 reportes...")
    try:
        barrera.wait()
    except:
        print("Algo fallo")

    print("[MAIN]: FASE DE DISPARO INICIADA!")
