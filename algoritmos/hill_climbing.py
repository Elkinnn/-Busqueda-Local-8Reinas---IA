from modelo.estado import heuristica
from utils.helpers import noop


def hill_climbing(estado_inicial, limite=100000, fun=noop):
    estado_actual = estado_inicial
    i = 0

    while i < limite:
        fun(estado_actual, i)

        h_actual = heuristica(estado_actual)

        if h_actual == 0:
            break

        mejor_estado = estado_actual
        mejor_h = h_actual

        for vecino in estado_actual.genera_hijos():
            h_vecino = heuristica(vecino)

            if h_vecino < mejor_h:
                mejor_estado = vecino
                mejor_h = h_vecino

        if mejor_estado == estado_actual:
            break

        estado_actual = mejor_estado
        i += 1

    return estado_actual