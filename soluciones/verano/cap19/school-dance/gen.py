"""CSES 1696 — School Dance: validador, generador aleatorio y casos fijos.

Varias respuestas válidas (cualquier emparejamiento máximo): se verifica con checker.py.
Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap19/school-dance soluciones/verano/cap19/school-dance/brute.py \
        soluciones/verano/cap19/school-dance/gen.py
"""
import random
import sys
from collections import deque

TITULO = "School Dance"
URL = "https://cses.fi/problemset/task/1696"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 500
MAXK = 1000


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    n, m, k = _enteros(lineas[0])
    assert 1 <= n <= MAXN and 1 <= m <= MAXN, f"n = {n} o m = {m} fuera de [1, 500]"
    assert 1 <= k <= MAXK, f"k = {k} fuera de [1, 1000]"
    assert len(lineas) == k + 2, f"se esperaban {k} parejas"
    vistas = set()
    for ln in lineas[1:-1]:
        a, b = _enteros(ln)
        assert 1 <= a <= n and 1 <= b <= m, f"pareja fuera de rango: {ln!r}"
        assert (a, b) not in vistas, f"pareja repetida: {ln!r} (el enunciado no lo dice; no las generamos)"
        vistas.add((a, b))


def entrada(n, m, P):
    return f"{n} {m} {len(P)}\n" + "".join(f"{a} {b}\n" for a, b in P)


def respuesta(n, m, P):
    """Hopcroft–Karp escrito aparte (BFS por capas + DFS iterativo)."""
    adj = [[] for _ in range(n + 1)]
    for a, b in P:
        adj[a].append(b)
    mu = [0] * (n + 1)  # niña de cada niño
    mv = [0] * (m + 1)  # niño de cada niña
    INF = float("inf")
    while True:
        dist = [INF] * (n + 1)
        dq = deque()
        for u in range(1, n + 1):
            if not mu[u]:
                dist[u] = 0
                dq.append(u)
        hay = False
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                w = mv[v]
                if not w:
                    hay = True
                elif dist[w] == INF:
                    dist[w] = dist[u] + 1
                    dq.append(w)
        if not hay:
            break
        it = [0] * (n + 1)
        for s in range(1, n + 1):
            if mu[s]:
                continue
            pila = [s]
            camino = []  # (u, v) usados
            while pila:
                u = pila[-1]
                if it[u] == len(adj[u]):
                    dist[u] = INF
                    pila.pop()
                    if camino:
                        camino.pop()
                    continue
                v = adj[u][it[u]]
                it[u] += 1
                w = mv[v]
                if not w:
                    camino.append((u, v))
                    for x, y in camino:
                        mu[x], mv[y] = y, x
                    break
                if dist[w] == dist[u] + 1:
                    camino.append((u, v))
                    pila.append(w)
    pares = [(mv[v], v) for v in range(1, m + 1) if mv[v]]
    return f"{len(pares)}\n" + "".join(f"{a} {b}\n" for a, b in pares)


def parejas(r, n, m, k):
    S = set()
    k = min(k, n * m)
    while len(S) < k:
        S.add((r.randint(1, n), r.randint(1, m)))
    S = list(S)
    r.shuffle(S)
    return S


def aleatorio(r):
    """Input al azar para el stress test (k <= 10 para que la fuerza bruta pruebe todo)."""
    n, m = r.randint(1, 5), r.randint(1, 5)
    return entrada(n, m, parejas(r, n, m, r.randint(1, min(10, n * m))))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3 2 4\n1 1\n1 2\n2 1\n3 1\n", "2\n1 2\n3 1\n")]

    def add(nombre, desc, n, m, P):
        c.append((nombre, desc, entrada(n, m, P), respuesta(n, m, P)))

    add("b1", "n = m = k = 1", 1, 1, [(1, 1)])
    add("b2", "todos quieren con la misma niña: 1 pareja", 4, 3, [(1, 2), (2, 2), (3, 2), (4, 2)])
    add("b3", "trampa para el codicioso: hay que reasignar (camino aumentante)", 3, 3,
        [(1, 1), (1, 2), (2, 1), (3, 2), (3, 3)])
    add("b4", "perfecto en cadena: cada niño i con las niñas i e i+1", 5, 5,
        [(i, i) for i in range(1, 6)] + [(i, i + 1) for i in range(1, 5)])
    add("b5", "niños y niñas que nadie elige", 6, 6, [(2, 3), (4, 3), (4, 5)])
    for k in range(1, 5):
        n, m = r.randint(3, 6), r.randint(3, 6)
        add(f"r{k}", "chico al azar", n, m, parejas(r, n, m, r.randint(3, 10)))
    add("g1", "n = m = 500, k = 1000 al azar", MAXN, MAXN, parejas(r, MAXN, MAXN, MAXK))
    # escalera: niño i con niñas i e i+1, orden que obliga a caminos aumentantes largos
    P = [(i, i + 1) for i in range(1, 500)] + [(i, i) for i in range(1, 501)]
    add("g2", "escalera de 500 (niño i con niñas i+1 e i): caminos aumentantes largos", MAXN, MAXN, P)
    P = parejas(r, 500, 2, 1000)
    add("g3", "500 niños y 2 niñas con todas las parejas: respuesta 2", MAXN, 2, P)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
