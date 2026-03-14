from modelo.estado import heuristica
from utils.helpers import noop
from math import exp
from random import random


class Temperatura:
    def __init__(self, temp_inicial=1000, temp_final=0.001, alpha=0.99):
        self.temperatura = temp_inicial
        self.temp_final = temp_final
        self.alpha = alpha

    def enfriar(self):
        self.temperatura = self.alpha * self.temperatura


def probabilidad(h_actual, h_vecino, temperatura):
    delta = h_vecino - h_actual
    return exp(-delta / temperatura)


def simulated_annealing(estado_inicial, temperatura, limite=100000, fun=noop):
    estado_actual = estado_inicial
    i = 0

    while i < limite and temperatura.temperatura > temperatura.temp_final:
        fun(estado_actual, i)

        h_actual = heuristica(estado_actual)

        if h_actual == 0:
            break

        vecino = estado_actual.genera_hijo()
        h_vecino = heuristica(vecino)

        delta = h_vecino - h_actual

        if delta <= 0:
            estado_actual = vecino
        else:
            if random() < probabilidad(h_actual, h_vecino, temperatura.temperatura):
                estado_actual = vecino

        temperatura.enfriar()
        i += 1

    return estado_actual