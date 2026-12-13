# Fuerza bruta: backtracking sobre todos los strings de n bits buscando un camino que pase por
# todos, cambiando un bit por paso (camino hamiltoniano en el hipercubo). Solo n chico.
import sys

n = int(sys.stdin.read())
N = 1 << n
usado = [False] * N
camino = []


def dfs(v):
    usado[v] = True
    camino.append(v)
    if len(camino) == N:
        return True
    for b in range(n):
        w = v ^ (1 << b)
        if not usado[w] and dfs(w):
            return True
    usado[v] = False
    camino.pop()
    return False


sys.setrecursionlimit(10000)
dfs(0)
print("\n".join(format(v, f"0{n}b") for v in camino))
