# Fuerza bruta: prueba todos los tríos de posiciones i < j < k.
import sys

n, x, *a = map(int, sys.stdin.read().split())
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            if a[i] + a[j] + a[k] == x:
                print(i + 1, j + 1, k + 1)
                sys.exit()
print("IMPOSSIBLE")
