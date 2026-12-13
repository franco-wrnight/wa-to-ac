# Fuerza bruta: DP niño por niño; formas[j] = maneras de repartir j manzanas entre los niños ya vistos.
# El primer niño recibe lo que sea y cada nuevo niño recibe 0, 1, ..., j. Enteros exactos; módulo al final.
import sys

n, m = map(int, sys.stdin.read().split())
formas = [1] * (m + 1)  # un niño: una forma para cada j
for _ in range(n - 1):
    nuevo = [0] * (m + 1)
    for j in range(m + 1):
        for k in range(j + 1):  # el niño nuevo recibe k
            nuevo[j] += formas[j - k]
    formas = nuevo
print(formas[m] % (10**9 + 7))
