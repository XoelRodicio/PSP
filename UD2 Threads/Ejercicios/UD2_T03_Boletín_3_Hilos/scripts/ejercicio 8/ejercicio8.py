import threading
import time

NUM_SATELITES = 3
# El hilo principal también espera por la barrera y 
# computa dentro de esta, así puede ser este el que pegue el tiro
barrera = threading.Barrier(NUM_SATELITES)
evento = threading.Event()

def reporte(nombre):
    print(f"{nombre} enviando reporte despues de los 10 segundos...")
    try:
        barrera.wait()
    except:
        pass
    print(f"{nombre} listo para disparar")

def satelite(nombre):
    print(f"Iniciando {nombre}")
    evento.wait()
    
    t = threading.Timer(10.0, reporte, (nombre,))
    t.start()
    t.join()

if __name__ == "__main__":
    s1 = threading.Thread(target=satelite, args=("Sat-A",))
    s2 = threading.Thread(target=satelite, args=("Sat-B",))
    s3 = threading.Thread(target=satelite, args=("Sat-C",))

    s1.start()
    s2.start()
    s3.start()

    time.sleep(1)
    print("[MAIN]: Dando la orden de rastreo...")
    evento.set()

    print("[MAIN]: Esperando a que pasen 10 seg y lleguen los 3 reportes...")
    s1.join()
    s2.join()
    s3.join()
    print("[MAIN]: FASE DE DISPARO INICIADA!")
    
