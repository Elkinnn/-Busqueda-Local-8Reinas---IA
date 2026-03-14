from modelo.estado import OchoReinasEstado, heuristica
from algoritmos.hill_climbing import hill_climbing
from utils.helpers import noop


def random_restart(veces=20, limite=100000, fun=noop):
    mejor_estado = None
    mejor_h = float("inf")

    for intento in range(veces):
        estado_inicial = OchoReinasEstado.nuevo()
        print(f"\n--- Reinicio {intento + 1} ---")

        resultado = hill_climbing(estado_inicial, limite=limite, fun=fun)
        h_resultado = heuristica(resultado)

        if h_resultado < mejor_h:
            mejor_estado = resultado
            mejor_h = h_resultado

        if h_resultado == 0:
            return resultado

    return mejor_estado