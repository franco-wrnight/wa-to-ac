# Fuerza bruta: desde cada inicio, avanza mientras no se repita ninguna canción.
import sys

n, *k = map(int, sys.stdin.read().split())
mejor = 0
for l in range(n):
    vistos = set()
    r = l
    while r < n and k[r] not in vistos:
        vistos.add(k[r])
        r += 1
    mejor = max(mejor, r - l)
print(mejor)
