"""CSES 1195 — Flight Discount: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap14/flight-discount soluciones/verano/cap14/flight-discount/brute.py \
        soluciones/verano/cap14/flight-discount/gen.py
"""
import heapq
import random
import sys

TITULO = "Flight Discount"
URL = "https://cses.fi/problemset/task/1195"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**5
MAXM = 2 * 10**5
MAXC = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    t = _enteros(lineas[0])
    assert len(t) == 2, "la primera línea debe tener n y m"
    n, m = t
    assert 2 <= n <= MAXN, f"n = {n} fuera de [2, 10^5]"
    assert 1 <= m <= MAXM, f"m = {m} fuera de [1, 2·10^5]"
    assert len(lineas) == m + 2, f"se esperaban {m} vuelos y hay {len(lineas) - 2}"
    adj = [[] for _ in range(n + 1)]
    for i in range(1, m + 1):
        e = _enteros(lineas[i])
        assert len(e) == 3, f"línea {i + 1}: se esperaban 3 números"
        a, b, c = e
        assert 1 <= a <= n and 1 <= b <= n, f"línea {i + 1}: ciudad fuera de [1, n]"
        assert 1 <= c <= MAXC, f"línea {i + 1}: precio fuera de [1, 10^9]"
        adj[a].append(b)
    vis = [False] * (n + 1)
    vis[1] = True
    pila = [1]
    while pila:
        for v in adj[pila.pop()]:
            if not vis[v]:
                vis[v] = True
                pila.append(v)
    assert vis[n], "el enunciado garantiza que se puede llegar de 1 a n"


def entrada(n, E):
    return f"{n} {len(E)}\n" + "".join(f"{a} {b} {c}\n" for a, b, c in E)


def _dijkstra(n, adj, s):
    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[s] = 0
    pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, c in adj[u]:
            if d + c < dist[v]:
                dist[v] = d + c
                heapq.heappush(pq, (d + c, v))
    return dist


def respuesta(n, E):
    """Otra idea: el vuelo rebajado a → b parte un camino mínimo 1 → a y otro b → n.
    respuesta = mín sobre vuelos de ida[a] + c/2 + vuelta[b], con Dijkstra desde 1 y desde n al revés."""
    ade = [[] for _ in range(n + 1)]
    atr = [[] for _ in range(n + 1)]
    for a, b, c in E:
        ade[a].append((b, c))
        atr[b].append((a, c))
    ida, vuelta = _dijkstra(n, ade, 1), _dijkstra(n, atr, n)
    return f"{min(ida[a] + c // 2 + vuelta[b] for a, b, c in E)}\n"


def al_azar(r, n, m, tope_c):
    """Garantiza un camino de 1 a n (una cadena por nodos al azar) y completa con vuelos al azar."""
    medio = r.sample(range(2, n), r.randint(0, min(n - 2, 4)))
    cad = [1] + medio + [n]
    E = [(x, y, r.randint(1, tope_c)) for x, y in zip(cad, cad[1:])]
    while len(E) < m:
        E.append((r.randint(1, n), r.randint(1, n), r.randint(1, tope_c)))
    r.shuffle(E)
    return E


def aleatorio(r):
    """Input al azar para el stress test (grafos chicos)."""
    n = r.randint(2, 6)
    return entrada(n, al_azar(r, n, r.randint(n, 12), r.choice([3, 20, MAXC])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3 4\n1 2 3\n2 3 1\n1 3 7\n2 1 5\n", "2\n")]

    def add(nombre, desc, n, E):
        c.append((nombre, desc, entrada(n, E), respuesta(n, E)))

    add("b1", "n = 2, un vuelo de precio 1: con cupón cuesta 0", 2, [(1, 2, 1)])
    add("b2", "precio impar: la mitad se redondea hacia abajo", 2, [(1, 2, 7)])
    add("b3", "vuelos dirigidos: la vuelta n → 1 barata no sirve", 3, [(1, 2, 10), (2, 3, 10), (3, 1, 1)])
    add("b4", "conviene un camino más caro con un vuelo enorme a mitad de precio",
        4, [(1, 2, 5), (2, 4, 5), (1, 3, 1), (3, 4, 100)])
    add("b5", "camino 1 → n de 3 vuelos de 10^9: 2,5·10^9 no cabe en int", 4,
        [(1, 2, MAXC), (2, 3, MAXC), (3, 4, MAXC)])
    add("b6", "vuelos repetidos entre las mismas ciudades y lazos", 3,
        [(1, 2, 8), (1, 2, 6), (2, 2, 1), (2, 3, 9), (1, 1, 4)])
    for k in range(1, 5):
        n = r.randint(4, 8)
        add(f"r{k}", "chico al azar", n, al_azar(r, n, r.randint(n, 16), 50))
    n = 5 * 10**4
    E = [(i, i + 1, MAXC) for i in range(1, n)]
    r.shuffle(E)
    add("g1", "n = 5·10^4, una cadena de vuelos de 10^9 (respuesta ~5·10^13)", n, E)
    add("g2", "n = 5·10^4, m = 8·10^4 al azar con precios hasta 10^9", n, al_azar(r, n, 8 * 10**4, MAXC))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
