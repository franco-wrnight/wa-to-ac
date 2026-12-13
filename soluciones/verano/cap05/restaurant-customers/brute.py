# Fuerza bruta: en cada instante de llegada cuenta a mano cuántos clientes están adentro
# (llegaron a esa hora o antes y todavía no se van). O(n^2): solo n chico.
import sys

n, *v = map(int, sys.stdin.read().split())
cl = [(v[2 * i], v[2 * i + 1]) for i in range(n)]
print(max(sum(1 for a, b in cl if a <= t < b) for t, _ in cl))
