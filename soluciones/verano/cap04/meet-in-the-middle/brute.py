# Fuerza bruta: recorre las 2^n máscaras y suma los elementos elegidos. Solo n chico.
import sys

n, x, *t = map(int, sys.stdin.read().split())
cnt = 0
for mask in range(1 << n):
    if sum(t[i] for i in range(n) if mask >> i & 1) == x:
        cnt += 1
print(cnt)
