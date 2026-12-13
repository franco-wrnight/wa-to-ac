# Fuerza bruta: arma la tabla completa, la ordena y toma el k-ésimo.
import sys

n, m, k = map(int, sys.stdin.read().split())
print(sorted(i * j for i in range(1, n + 1) for j in range(1, m + 1))[k - 1])
