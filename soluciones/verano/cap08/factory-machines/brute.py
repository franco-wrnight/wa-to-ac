# Fuerza bruta: simula segundo a segundo; en el segundo T cada máquina terminó T // k_i productos.
import sys

n, t, *k = map(int, sys.stdin.read().split())
T = 0
while sum(T // v for v in k) < t:
    T += 1
print(T)
