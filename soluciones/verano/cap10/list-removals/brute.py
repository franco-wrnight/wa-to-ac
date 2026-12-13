# Fuerza bruta: una lista de Python y pop en la posición pedida.
import sys

tok = list(map(int, sys.stdin.read().split()))
n = tok[0]
xs = tok[1:1 + n]
print(*[xs.pop(p - 1) for p in tok[1 + n:1 + 2 * n]])
