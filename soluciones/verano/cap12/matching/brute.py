# Fuerza bruta: prueba las N! formas de asignar a cada hombre una mujer distinta y cuenta las
# compatibles. Solo para N chico.
import sys
from itertools import permutations

d = list(map(int, sys.stdin.read().split()))
n = d[0]
a = [d[1 + i * n: 1 + (i + 1) * n] for i in range(n)]
print(sum(all(a[i][p[i]] for i in range(n)) for p in permutations(range(n))) % (10**9 + 7))
