import threading
import time

evento_inicio = threading.Event()

def juez():
    print("\n¡Bang!")
    evento_inicio.set()

def corredor(corredor_id):
    print(f"[Corredor {corredor_id}] Esperando la señal del juez...")
    evento_inicio.wait()
    print(f"[Corredor {corredor_id}] ¡Señal recibida! Iniciando la carrera")

if __name__ == "__main__":
    t = threading.Timer(5.0, juez)
    
    corredores = []
    for i in range(1, 6):
        h = threading.Thread(target=corredor, args=(i,))
        corredores.append(h)
        h.start()
    
    print(f"[Main] El juez se prepara. La cuenta atrás durará 5.0 segundos")
    t.start()
    
    time.sleep(1)
    print("[Main] Los corredores esperan a la señal del juez")

    h.join()
    t.join() 

    print("[Main] C'est fini")
