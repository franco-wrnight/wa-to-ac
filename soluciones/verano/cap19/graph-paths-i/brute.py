# Fuerza bruta: avanza k pasos contando de a uno los caminos que terminan en cada nodo
# (sin exponenciación). Solo para k chico.
import sys

d = list(map(int, sys.stdin.read().split()))
n, m, k = d[0], d[1], d[2]
E = [(d[3 + 2 * i], d[4 + 2 * i]) for i in range(m)]
cuantos = [0] * (n + 1)
cuantos[1] = 1
for _ in range(k):
    nuevo = [0] * (n + 1)
    for a, b in E:
        nuevo[b] += cuantos[a]
    cuantos = [x % (10**9 + 7) for x in nuevo]
print(cuantos[n])
