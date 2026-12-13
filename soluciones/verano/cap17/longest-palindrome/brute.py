# Fuerza bruta: prueba todos los substrings, de más largo a más corto, y devuelve el primero
# que se lee igual al revés.
import sys

s = sys.stdin.read().split()[0]
n = len(s)
for L in range(n, 0, -1):
    hecho = False
    for i in range(n - L + 1):
        t = s[i:i + L]
        if t == t[::-1]:
            print(t)
            hecho = True
            break
    if hecho:
        break
