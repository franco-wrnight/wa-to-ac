# Fuerza bruta: suma cada subarreglo [l, r] y cuenta los divisibles por n.
import sys

n, *a = map(int, sys.stdin.read().split())
cnt = 0
for l in range(n):
    s = 0
    for r in range(l, n):
        s += a[r]
        if s % n == 0:
            cnt += 1
print(cnt)
