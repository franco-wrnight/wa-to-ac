# Fuerza bruta: mientras algún elemento sea menor que el anterior, súbelo en 1 y cuenta.
# Nunca sube un elemento más de lo necesario, así que cuenta el mínimo. Solo para valores chicos.
import sys

n, *x = map(int, sys.stdin.read().split())
pasos = 0
while True:
    malo = next((i for i in range(1, n) if x[i] < x[i - 1]), None)
    if malo is None:
        break
    x[malo] += 1
    pasos += 1
print(pasos)
