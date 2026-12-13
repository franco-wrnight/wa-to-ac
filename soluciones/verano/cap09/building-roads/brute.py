# Fuerza bruta: cada ciudad parte con su propia etiqueta y, mientras algún camino una dos
# etiquetas distintas, ambas toman la menor. Al final hay una etiqueta por componente;
# se une la ciudad-etiqueta de cada componente con la de la primera.
import sys

n, m, *xs = map(int, sys.stdin.read().split())
aristas = list(zip(xs[0::2], xs[1::2]))
lab = list(range(n + 1))
cambio = True
while cambio:
    cambio = False
    for a, b in aristas:
        if lab[a] != lab[b]:
            lab[a] = lab[b] = min(lab[a], lab[b])
            cambio = True
reps = sorted(set(lab[1:]))
print(len(reps) - 1)
for v in reps[1:]:
    print(reps[0], v)
