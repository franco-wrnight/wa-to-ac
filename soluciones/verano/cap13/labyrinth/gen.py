"""CSES 1193 — Labyrinth: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap13/labyrinth soluciones/verano/cap13/labyrinth/brute.py \
        soluciones/verano/cap13/labyrinth/gen.py
Hay varios caminos más cortos válidos: ./cses test usa checker.py.
"""
import random
import sys
from collections import deque

TITULO = "Labyrinth"
URL = "https://cses.fi/problemset/task/1193"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 1000


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    t = lineas[0].split(" ")
    assert len(t) == 2 and all(x.isdigit() and str(int(x)) == x for x in t), "primera línea mal escrita"
    n, m = map(int, t)
    assert 1 <= n <= MAXN and 1 <= m <= MAXN, "n o m fuera de [1, 1000]"
    assert len(lineas) == n + 2, f"se esperaban {n} filas y hay {len(lineas) - 2}"
    cuenta = {"A": 0, "B": 0}
    for i in range(1, n + 1):
        f = lineas[i]
        assert len(f) == m, f"fila {i} no tiene {m} caracteres"
        assert set(f) <= set(".#AB"), f"fila {i} tiene caracteres que no son . # A B"
        cuenta["A"] += f.count("A")
        cuenta["B"] += f.count("B")
    assert cuenta == {"A": 1, "B": 1}, "debe haber exactamente una A y una B"


def entrada(g):
    return f"{len(g)} {len(g[0])}\n" + "".join("".join(f) + "\n" for f in g)


def largo(g):
    """BFS en Python: solo el largo del camino más corto (o None). El checker no usa más."""
    n, m = len(g), len(g[0])
    flat = "".join("".join(f) for f in g)
    a, b = flat.index("A"), flat.index("B")
    dist = [-1] * (n * m)
    dist[a] = 0
    q = deque([a])
    while q:
        u = q.popleft()
        x, y = divmod(u, m)
        for v, ok in ((u - m, x > 0), (u + m, x < n - 1), (u - 1, y > 0), (u + 1, y < m - 1)):
            if ok and dist[v] < 0 and flat[v] != "#":
                dist[v] = dist[u] + 1
                q.append(v)
    return None if dist[b] < 0 else dist[b]


def respuesta(g):
    L = largo(g)
    return "NO\n" if L is None else f"YES\n{L}\n"


def al_azar(r, n, m, dens):
    g = [["#" if r.random() < dens else "." for _ in range(m)] for _ in range(n)]
    celdas = r.sample(range(n * m), 2)
    (ax, ay), (bx, by) = divmod(celdas[0], m), divmod(celdas[1], m)
    g[ax][ay], g[bx][by] = "A", "B"
    return g


def aleatorio(r):
    """Input al azar para el stress test (grillas chicas)."""
    n, m = r.randint(1, 6), r.randint(1, 6)
    if n * m < 2:
        m = 2
    return entrada(al_azar(r, n, m, r.choice([0.0, 0.2, 0.4])))


def serpiente(n, m):
    """Pasillo en zigzag que recorre toda la grilla: A arriba a la izquierda, B al final."""
    g = [["." for _ in range(m)] for _ in range(n)]
    for i in range(1, n, 2):
        hueco = m - 1 if (i // 2) % 2 == 0 else 0
        for j in range(m):
            if j != hueco:
                g[i][j] = "#"
    g[0][0] = "A"
    ult = n - 1 if n % 2 == 1 else n - 2
    g[ult][m - 1 if (ult // 2) % 2 == 0 else 0] = "B"
    return g


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5 8\n########\n#.A#...#\n#.##.#B#\n#......#\n########\n",
          "YES\n9\nLDDRRRRRU\n")]

    def add(nombre, desc, g):
        c.append((nombre, desc, entrada(g), respuesta(g)))

    add("b1", "1x2: A y B vecinos", [list("AB")])
    add("b2", "1x3 con pared entre A y B: NO", [list("A#B")])
    add("b3", "sin paredes alrededor: el camino puede ir por el borde del mapa", [list("A.."), list("..B")])
    add("b4", "B encerrada", [list("A..."), list(".###"), list(".#B#"), list(".###")])
    add("b5", "columna 5x1, B arriba de A (camino UUUU)", [list("B"), list("."), list("."), list("."), list("A")])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", al_azar(r, r.randint(3, 8), r.randint(3, 8), 0.3))
    add("g1", "1000x1000 serpiente: camino de ~5·10^5 pasos", serpiente(MAXN, MAXN))
    while True:  # al azar hasta que haya camino (el NO grande no aporta nada)
        g = al_azar(r, MAXN, MAXN, 0.3)
        for f in g:
            for j, ch in enumerate(f):
                if ch in "AB":
                    f[j] = "."
        g[0][0], g[MAXN - 1][MAXN - 1] = "A", "B"
        if largo(g) is not None:
            break
    add("g2", "1000x1000 con 30% de paredes, A y B en esquinas opuestas, con camino", g)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
