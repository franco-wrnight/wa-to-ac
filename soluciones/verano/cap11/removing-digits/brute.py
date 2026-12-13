# Fuerza bruta: BFS desde n; cada paso resta uno de los dígitos (no nulos) del número actual.
# La distancia a 0 es el mínimo de pasos.
import sys

n = int(sys.stdin.read())
dist = {n: 0}
cola = [n]
for x in cola:
    if x == 0:
        break
    for d in set(str(x)):
        y = x - int(d)
        if d != "0" and y not in dist:
            dist[y] = dist[x] + 1
            cola.append(y)
print(dist[0])
