# Fuerza bruta: prueba todas las secuencias de saltos (de 1 a K piedras) desde la piedra 1
# hasta la n y se queda con el costo mínimo. Exponencial: solo para n chico.
import sys

n, k, *h = map(int, sys.stdin.read().split())


def mejor(i):
    if i == n - 1:
        return 0
    return min(abs(h[j] - h[i]) + mejor(j) for j in range(i + 1, min(n, i + k + 1)))


print(mejor(0))
