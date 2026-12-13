# Fuerza bruta: 2^n exacto con enteros de Python (sin reducir en el camino) y recién al final módulo.
import sys

n = int(sys.stdin.read())
print(2**n % (10**9 + 7))
