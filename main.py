from modelo.estado import OchoReinasEstado, heuristica
from algoritmos.hill_climbing import hill_climbing
from algoritmos.simulated_annealing import simulated_annealing, Temperatura
from algoritmos.random_restart import random_restart
import time


def imprimir_solucion(estado):
    solucion = "SI" if heuristica(estado) == 0 else "NO"
    print(f"{estado}, solucion?: {solucion}, {heuristica(estado)}")


if __name__ == "__main__":
    estado_inicial = OchoReinasEstado.nuevo()

    print("ESTADO INICIAL")
    print(estado_inicial)
    print()

    print("SOLUCION CON HILL CLIMBING")
    inicio = time.time()
    resultado_hc = hill_climbing(estado_inicial, fun=print)
    fin = time.time()
    imprimir_solucion(resultado_hc)
    print(f"Complejidad temporal: {fin - inicio}")
    print()

    print("SOLUCION CON TEMPLADO SIMULADO")
    inicio = time.time()
    temperatura = Temperatura()
    resultado_sa = simulated_annealing(estado_inicial, temperatura, fun=print)
    fin = time.time()
    imprimir_solucion(resultado_sa)
    print(f"Complejidad temporal: {fin - inicio}")
    print()

    print("SOLUCION CON REINICIO ALEATORIO")
    inicio = time.time()
    resultado_rr = random_restart(fun=print)
    fin = time.time()
    imprimir_solucion(resultado_rr)
    print(f"Complejidad temporal: {fin - inicio}")