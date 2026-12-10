import threading
import time
import random

NUM_DESARROLLADORES = 5

barrera_encuentro = threading.Barrier(NUM_DESARROLLADORES)

def desarrollador(id_des):
    tiempo_prep = random.uniform(3.0, 8.0)
    print(f"[Desarrollador {id_des}] Preparándose para la fase de codificicación (t={tiempo_prep:.2f}s...)")
    time.sleep(tiempo_prep)

    try:
        print(f"[Desarrollador {id_des}] Ha terminado la fase de codificación. Esperando a los demás...")
        barrera_encuentro.wait()
    except threading.BrokenBarrierError:
        print(f"[Desarrollador {id_des}] ¡La barrera se rompió!")
        return

    print(f"[Desarrollador {id_des}] ¡Todos acabaron! Iniciando reunión de integración. ✡️") 
    time.sleep(1)

if __name__ == "__main__":
    desarrolladores = [threading.Thread(target=desarrollador, args=(i,)) for i in range(1, NUM_DESARROLLADORES + 1)]

    for des in desarrolladores:
        des.start()

    for des in desarrolladores:
        des.join()

    print("\n[Main] Todas las fases del trabajo han finalizado.")