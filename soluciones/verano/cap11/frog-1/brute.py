# Fuerza bruta: prueba todas las secuencias de saltos (de 1 o de 2) desde la piedra 1 hasta
# la n y se queda con el costo mínimo. Exponencial: solo para n chico.
import sys

n, *h = map(int, sys.stdin.read().split())


def mejor(i):
    if i == n - 1:
        return 0
    return min(abs(h[j] - h[i]) + mejor(j) for j in (i + 1, i + 2) if j < n)


print(mejor(0))
