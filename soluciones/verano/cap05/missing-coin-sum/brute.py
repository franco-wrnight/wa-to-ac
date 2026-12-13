# Fuerza bruta: arma el conjunto de todas las sumas de subconjuntos y busca el menor positivo que
# falta. Solo n y valores chicos (o con pocas sumas distintas).
import sys

n, *x = map(int, sys.stdin.read().split())
sumas = {0}
for c in x:
    sumas |= {s + c for s in sumas}
k = 1
while k in sumas:
    k += 1
print(k)
