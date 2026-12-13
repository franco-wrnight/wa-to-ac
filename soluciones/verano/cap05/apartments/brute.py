# Fuerza bruta: matching bipartito máximo (caminos aumentantes de Kuhn) entre postulantes y
# departamentos, con arista si |a_i - b_j| <= k. Sin ordenar ni codicia. Solo n, m chicos.
import sys

v = list(map(int, sys.stdin.read().split()))
n, m, k = v[:3]
a, b = v[3:3 + n], v[3 + n:3 + n + m]
dueno = [-1] * m


def aumentar(i, visto):
    for j in range(m):
        if abs(a[i] - b[j]) <= k and not visto[j]:
            visto[j] = True
            if dueno[j] == -1 or aumentar(dueno[j], visto):
                dueno[j] = i
                return True
    return False


print(sum(aumentar(i, [False] * m) for i in range(n)))
