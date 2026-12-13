# Fuerza bruta: simula los cambios en una lista y compara cada substring con su reverso.
import sys

datos = sys.stdin.read().split()
n, m = int(datos[0]), int(datos[1])
s = list(datos[2])
p = 3
res = []
for _ in range(m):
    t = datos[p]
    if t == "1":
        s[int(datos[p + 1]) - 1] = datos[p + 2]
    else:
        a, b = int(datos[p + 1]) - 1, int(datos[p + 2])
        sub = s[a:b]
        res.append("YES" if sub == sub[::-1] else "NO")
    p += 3
print("\n".join(res))
