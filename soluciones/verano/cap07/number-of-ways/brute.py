# Fuerza bruta: prueba todo par de cortes 1 <= i < j < n y suma las tres partes.
import sys

n, *a = map(int, sys.stdin.read().split())
cnt = 0
for i in range(1, n):
    for j in range(i + 1, n):
        if sum(a[:i]) == sum(a[i:j]) == sum(a[j:]):
            cnt += 1
print(cnt)
