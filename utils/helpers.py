from modelo.estado import heuristica


def noop(*args, **kwargs):
    pass


def imprimir_estado(estado, iteracion=None):
    ataques = heuristica(estado)

    if iteracion is not None:
        print(f"[Paso {iteracion}]")
    else:
        print("[Estado]")

    print(f"Posicion de reinas: {estado.reinas}")
    print(f"Ataques: {ataques}")
    print("-" * 40)