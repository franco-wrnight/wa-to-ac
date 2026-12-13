# Fuerza bruta: prueba cada largo L de mayor a menor; t = prefijo de largo L sirve si también
# es sufijo y aparece en alguna posición i con 1 <= i y i + L <= n - 1 (ni al inicio ni al final).
import sys

s = sys.stdin.read().split()[0]
n = len(s)
for L in range(n - 1, 0, -1):
    t = s[:L]
    if s[n - L:] == t and any(s[i:i + L] == t for i in range(1, n - L)):
        print(t)
        break
else:
    print("Just a legend")
