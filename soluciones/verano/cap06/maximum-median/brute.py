# Fuerza bruta: prueba todas las formas de repartir a lo más k incrementos entre los n
# elementos, ordena cada resultado y se queda con la mayor mediana. Solo para n y k chicos.
import sys

n, k, *a = map(int, sys.stdin.read().split())
mejor = 0


def repartir(i, quedan, b):
    global mejor
    if i == n:
        mejor = max(mejor, sorted(b)[n // 2])
        return
    for d in range(quedan + 1):
        b.append(a[i] + d)
        repartir(i + 1, quedan - d, b)
        b.pop()


repartir(0, k, [])
print(mejor)
