import threading
import time

def ejecutar_backup():
    print("\n¡Backup realizado!\n")

def trabajo_en_curso():
    print("[Trabajo] Iniciando trabajo en curso...")
    for segundo in range(1, 16):
        time.sleep(1)
        print(f"[Trabajo] Segundo {segundo}/15")
    print("[Trabajo] Trabajo finalizado")

if __name__ == "__main__":
    t = threading.Timer(10.0, ejecutar_backup)
    
    print(f"[Main] Sistema iniciado")

    t.start()
    
    trabajo_en_curso()

    t.join()

    print("[Main] C'est fini")
