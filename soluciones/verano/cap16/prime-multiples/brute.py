# Fuerza bruta: recorrer 1..n y contar los divisibles por algún a_i. Solo para n chico.
import sys

n, k, *a = map(int, sys.stdin.read().split())
if n > 10**6:
    sys.exit("n demasiado grande para la fuerza bruta")
print(sum(any(x % p == 0 for p in a) for x in range(1, n + 1)))
