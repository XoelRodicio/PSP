import threading
import time

evento_inicio = threading.Event()

def ejecutar_backup():
    print("¡Backup realizado!")

def tarea_larga():
    print("\n[Temporizador]: ¡El tiempo ha terminado! Enviando la señal de inicio.")
    evento_inicio.set()

def hilo_esperador():
    print("[Esperador] Esperando la señal del Timer...")
    evento_inicio.wait()
    print("[Esperador] ¡Señal recibida! Iniciando el trabajo principal.")

if __name__ == "__main__":
    t = threading.Timer(15.0, tarea_larga)
    
    h_esperador = threading.Thread(target=hilo_esperador)
    
    h_esperador.start()
    
    print(f"[Main] Timer iniciado. La cuenta atrás durará {t.interval} segundos.")
    t.start()
    
    time.sleep(1)
    print("[Main] El programa principal sigue trabajando mientras el Timer espera...")

    h_esperador.join()
    t.join()

    print("[Main] Programa finalizado.")