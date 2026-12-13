# Fuerza bruta: recorre los 2^n subconjuntos no vacíos y junta sus sumas. Solo para n chico.
import sys

n, *x = map(int, sys.stdin.read().split())
sumas = set()
for mask in range(1, 1 << n):
    sumas.add(sum(x[i] for i in range(n) if mask >> i & 1))
s = sorted(sumas)
print(len(s))
print(*s)
