# Fuerza bruta: todas las parejas, distancia al cuadrado con enteros de Python.
import sys

d = list(map(int, sys.stdin.read().split()))
n = d[0]
P = [(d[1 + 2 * i], d[2 + 2 * i]) for i in range(n)]
print(min((P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2
          for i in range(n) for j in range(i + 1, n)))
