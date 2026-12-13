# Fuerza bruta: para cada día recorre todas las tiendas y cuenta las que cuestan <= m.
import sys

d = list(map(int, sys.stdin.read().split()))
n = d[0]
x = d[1:1 + n]
q = d[1 + n]
for m in d[2 + n:2 + n + q]:
    print(sum(1 for v in x if v <= m))
