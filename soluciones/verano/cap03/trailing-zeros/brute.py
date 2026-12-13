# Fuerza bruta: calcula n! con enteros de Python y cuenta los ceros del final. Solo n chico.
import sys

n = int(sys.stdin.read())
f = 1
for i in range(2, n + 1):
    f *= i
ceros = 0
while f % 10 == 0:
    f //= 10
    ceros += 1
print(ceros)
