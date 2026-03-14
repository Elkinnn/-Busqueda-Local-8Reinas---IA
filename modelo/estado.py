import random


class OchoReinasEstado:

    def __init__(self, reinas: tuple):
        self.reinas = reinas

    def genera_hijos(self):
        hijos = []
        n = len(self.reinas)

        for i, reina in enumerate(self.reinas):
            fila_actual, columna = reina

            for nueva_fila in range(n):
                if nueva_fila != fila_actual:
                    nuevas_reinas = list(self.reinas)
                    nuevas_reinas[i] = (nueva_fila, columna)
                    hijos.append(OchoReinasEstado(tuple(nuevas_reinas)))

        return hijos

    def genera_hijo(self):
        n = len(self.reinas)

        i = random.randrange(n)
        fila_actual, columna = self.reinas[i]

        nueva_fila = random.randrange(n)
        while nueva_fila == fila_actual:
            nueva_fila = random.randrange(n)

        nuevas_reinas = list(self.reinas)
        nuevas_reinas[i] = (nueva_fila, columna)

        return OchoReinasEstado(tuple(nuevas_reinas))

    @staticmethod
    def nuevo():
        n = 8
        reinas = []

        for columna in range(n):
            fila = random.randrange(n)
            reinas.append((fila, columna))

        return OchoReinasEstado(tuple(reinas))

    def __repr__(self):
        return f"Reinas: {self.reinas}"


def calcula_ataques(estado):
    ataques = 0
    reinas = estado.reinas

    for i in range(len(reinas)):
        fila1, col1 = reinas[i]

        for j in range(i + 1, len(reinas)):
            fila2, col2 = reinas[j]

            if (
                fila1 == fila2
                or col1 == col2
                or abs(fila1 - fila2) == abs(col1 - col2)
            ):
                ataques += 1

    return ataques


def heuristica(estado):
    return calcula_ataques(estado)