from modelo.estado import OchoReinasEstado, heuristica
from algoritmos.hill_climbing import hill_climbing
from algoritmos.simulated_annealing import simulated_annealing, Temperatura
from algoritmos.random_restart import random_restart

import time


def imprimir_estado(estado, paso=None):
    ataques = heuristica(estado)

    if paso is not None:
        print(f"[Paso {paso}]")
    else:
        print("[Estado]")

    print(f"Posicion de reinas: {estado.reinas}")
    print(f"Ataques: {ataques}")
    print("-" * 40)


def imprimir_solucion(nombre_algoritmo, estado, tiempo):
    ataques = heuristica(estado)
    solucion = "SI" if ataques == 0 else "NO"

    print(f"RESULTADO FINAL - {nombre_algoritmo}")
    print(f"Posicion final: {estado.reinas}")
    print(f"Solucion: {solucion}")
    print(f"Ataques finales: {ataques}")
    print(f"Tiempo de ejecucion: {tiempo:.6f} segundos")
    print("=" * 50)
    print()


if __name__ == "__main__":
    estado_inicial = OchoReinasEstado.nuevo()

    print("=" * 50)
    print("ESTADO INICIAL")
    print(f"Posicion de reinas: {estado_inicial.reinas}")
    print(f"Ataques iniciales: {heuristica(estado_inicial)}")
    print("=" * 50)
    print()

    print("HILL CLIMBING")
    inicio = time.time()
    resultado_hc = hill_climbing(estado_inicial, fun=imprimir_estado)
    fin = time.time()
    imprimir_solucion("HILL CLIMBING", resultado_hc, fin - inicio)

    print("TEMPLADO SIMULADO")
    inicio = time.time()
    temperatura = Temperatura()
    resultado_sa = simulated_annealing(estado_inicial, temperatura, fun=imprimir_estado)
    fin = time.time()
    imprimir_solucion("TEMPLADO SIMULADO", resultado_sa, fin - inicio)

    print("REINICIO ALEATORIO")
    inicio = time.time()
    resultado_rr = random_restart(fun=imprimir_estado)
    fin = time.time()
    imprimir_solucion("REINICIO ALEATORIO", resultado_rr, fin - inicio)