# Fuerza bruta: pone baldosas de a una a lo largo de cada lado hasta cubrirlo (sin división) y
# cuenta las baldosas de la grilla. Solo para n/a y m/a chicos.
import sys

n, m, a = map(int, sys.stdin.read().split())


def baldosas(lado):
    cubierto = cnt = 0
    while cubierto < lado:
        cubierto += a
        cnt += 1
    return cnt


filas, cols = baldosas(n), baldosas(m)
total = 0
for _ in range(filas):
    for _ in range(cols):
        total += 1
print(total)
