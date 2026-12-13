# Fuerza bruta: cada ciudad parte con su propia etiqueta y, mientras algún camino una dos
# etiquetas distintas, ambas toman la menor. Al final hay una etiqueta por componente; se unen
# en cadena. Solo para grafos chicos.
import sys

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
aristas = [(d[2 + 2 * i], d[3 + 2 * i]) for i in range(m)]
et = list(range(n + 1))
cambio = True
while cambio:
    cambio = False
    for a, b in aristas:
        if et[a] != et[b]:
            et[a] = et[b] = min(et[a], et[b])
            cambio = True
reps = sorted(set(et[1:]))
print(len(reps) - 1)
for x, y in zip(reps, reps[1:]):
    print(x, y)
