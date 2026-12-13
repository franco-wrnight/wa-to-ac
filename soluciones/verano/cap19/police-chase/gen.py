"""CSES 1695 — Police Chase: validador, generador aleatorio y casos fijos.

Varias respuestas válidas (cualquier corte mínimo, en cualquier orden): se verifica con checker.py.
Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap19/police-chase soluciones/verano/cap19/police-chase/brute.py \
        soluciones/verano/cap19/police-chase/gen.py
"""
import random
import sys
from collections import deque

TITULO = "Police Chase"
URL = "https://cses.fi/problemset/task/1695"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 500
MAXM = 1000


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    n, m = _enteros(lineas[0])
    assert 2 <= n <= MAXN, f"n = {n} fuera de [2, 500]"
    assert 1 <= m <= MAXM, f"m = {m} fuera de [1, 1000]"
    assert len(lineas) == m + 2, f"se esperaban {m} calles"
    vistas = set()
    for ln in lineas[1:-1]:
        a, b = _enteros(ln)
        assert 1 <= a <= n and 1 <= b <= n, f"calle fuera de rango: {ln!r}"
        assert a != b, f"calle de un cruce a sí mismo: {ln!r} (el enunciado no las menciona; no las generamos)"
        e = frozenset((a, b))
        assert e not in vistas, f"calle repetida: {ln!r}"
        vistas.add(e)


def entrada(n, E):
    return f"{n} {len(E)}\n" + "".join(f"{a} {b}\n" for a, b in E)


def respuesta(n, E):
    """Ford–Fulkerson con DFS escrito aparte (flujo = cota inferior de cualquier corte) y el corte
    de los alcanzables en el residual."""
    cap = {}
    adj = [[] for _ in range(n + 1)]
    for a, b in E:
        for u, v in ((a, b), (b, a)):
            if (u, v) not in cap:
                adj[u].append(v)
            cap[(u, v)] = cap.get((u, v), 0) + 1

    def camino():
        par = {1: None}
        dq = deque([1])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in par and cap[(u, v)] > 0:
                    par[v] = u
                    dq.append(v)
        return par

    while True:
        par = camino()
        if n not in par:
            break
        v = n
        while par[v] is not None:
            u = par[v]
            cap[(u, v)] -= 1
            cap[(v, u)] += 1
            v = u
    corte = [(a, b) for a, b in E if (a in par) != (b in par)]
    return f"{len(corte)}\n" + "".join(f"{a} {b}\n" for a, b in corte)


def grafo(r, n, m):
    todas = [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1)]
    E = r.sample(todas, min(m, len(todas))) if len(todas) <= 5000 else None
    if E is None:
        S = set()
        while len(S) < m:
            a, b = r.sample(range(1, n + 1), 2)
            S.add((min(a, b), max(a, b)))
        E = list(S)
    E = [(b, a) if r.random() < 0.5 else (a, b) for a, b in E]
    r.shuffle(E)
    return E


def aleatorio(r):
    """Grafo chico al azar (m <= 10 para que la fuerza bruta pruebe todos los subconjuntos)."""
    n = r.randint(2, 6)
    m = r.randint(1, min(10, n * (n - 1) // 2))
    return entrada(n, grafo(r, n, m))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 5\n1 2\n1 3\n2 3\n3 4\n1 4\n", "2\n3 4\n1 4\n")]

    def add(nombre, desc, n, E):
        c.append((nombre, desc, entrada(n, E), respuesta(n, E)))

    add("b1", "n = 2 con la calle directa", 2, [(1, 2)])
    add("b2", "1 y n ya están desconectados: 0 calles", 4, [(1, 2), (3, 4)])
    add("b3", "calles escritas al revés (b a)", 3, [(2, 1), (3, 2)])
    add("b4", "dos caminos disjuntos", 5, [(1, 2), (2, 5), (1, 3), (3, 4), (4, 5)])
    add("b5", "cuello de botella en el medio (puente)", 6,
        [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5), (4, 6), (5, 6)])
    add("b6", "trampa: hay que usar una arista en el sentido contrario del flujo",
        6, [(1, 2), (1, 3), (2, 4), (3, 4), (2, 5), (4, 6), (5, 6), (3, 5)])
    for k in range(1, 5):
        n = r.randint(5, 8)
        add(f"r{k}", "chico al azar", n, grafo(r, n, r.randint(5, 10)))
    add("g1", "n = 500, m = 1000 al azar", MAXN, grafo(r, MAXN, MAXM))
    # completo de 45 nodos (990 aristas) + camino hasta 500: corte mínimo 1 en el camino
    k = 45
    E = [(a, b) for a in range(1, k + 1) for b in range(a + 1, k + 1)]
    E += [(v, v + 1) for v in range(k, k + 10)]
    E = E[:MAXM]
    nn = max(max(e) for e in E)
    add("g2", "K45 (990 calles) con 1 adentro y n = 55 al final de una cola: corte 1", nn, E)
    k = 45
    E = [(a, b) for a in range(1, k) for b in range(a + 1, k)] + [(a, k) for a in range(2, k)]
    E = E[:MAXM]
    add("g3", "K44 más n = 45 unido a todos salvo a 1: el corte son las 43 calles de n", k, E)
    A = [(a, b) for a in range(1, 33) for b in range(a + 1, 33)]
    B = [(a + 32, b + 32) for a, b in A]
    puentes = [(a, b + 32) for a, b in zip(r.sample(range(1, 33), 8), r.sample(range(1, 33), 8))]
    E = A + B + puentes
    r.shuffle(E)
    add("g4", "dos K32 (1 en uno, n = 64 en el otro) unidos por 8 puentes: corte 8 en el medio", 64, E)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
