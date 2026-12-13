"""CSES 1194 — Monsters: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap13/monsters soluciones/verano/cap13/monsters/brute.py \
        soluciones/verano/cap13/monsters/gen.py
Hay varios caminos válidos: ./cses test usa checker.py.
"""
import random
import sys
from collections import deque

TITULO = "Monsters"
URL = "https://cses.fi/problemset/task/1194"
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
    a = 0
    for i in range(1, n + 1):
        f = lineas[i]
        assert len(f) == m, f"fila {i} no tiene {m} caracteres"
        assert set(f) <= set(".#AM"), f"fila {i} tiene caracteres que no son . # A M"
        a += f.count("A")
    assert a == 1, "debe haber exactamente una A"


def entrada(g):
    return f"{len(g)} {len(g[0])}\n" + "".join("".join(f) + "\n" for f in g)


def _bfs(flat, n, m, origenes, puede):
    INF = float("inf")
    dist = [INF] * (n * m)
    q = deque(origenes)
    for o in origenes:
        dist[o] = 0
    while q:
        u = q.popleft()
        x, y = divmod(u, m)
        for v, ok in ((u - m, x > 0), (u + m, x < n - 1), (u - 1, y > 0), (u + 1, y < m - 1)):
            if ok and dist[v] == INF and flat[v] != "#" and puede(v, dist[u] + 1):
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def respuesta(g):
    """Solo YES o NO (el checker no usa más): ¿llego a algún borde antes que los monstruos?"""
    n, m = len(g), len(g[0])
    flat = "".join("".join(f) for f in g)
    dm = _bfs(flat, n, m, [i for i, ch in enumerate(flat) if ch == "M"], lambda v, t: True)
    da = _bfs(flat, n, m, [flat.index("A")], lambda v, t: t < dm[v])
    borde = any(da[v] < float("inf") for v in range(n * m)
                if v < m or v >= (n - 1) * m or v % m in (0, m - 1))
    return "YES\n" if borde else "NO\n"


def al_azar(r, n, m, pared, monstruo):
    g = [["#" if r.random() < pared else "M" if r.random() < monstruo else "." for _ in range(m)]
         for _ in range(n)]
    x, y = divmod(r.randrange(n * m), m)
    g[x][y] = "A"
    return g


def aleatorio(r):
    """Input al azar para el stress test (grillas chicas)."""
    n, m = r.randint(1, 6), r.randint(1, 6)
    return entrada(al_azar(r, n, m, r.choice([0.0, 0.2, 0.4]), r.choice([0.0, 0.05, 0.15])))


def serpiente(n, m, a, mon):
    """Borde de paredes salvo una salida, y adentro un pasillo en zigzag que termina en la salida.
    a y mon son índices sobre el pasillo (0 = el extremo lejos de la salida)."""
    g = [["#"] * m for _ in range(n)]
    pas = []
    for k, i in enumerate(range(1, n - 1, 2)):
        cols = range(1, m - 1) if k % 2 == 0 else range(m - 2, 0, -1)
        fila = [(i, j) for j in cols]
        pas += fila
        if i + 1 < n - 1 and i + 2 < n - 1:
            pas.append((i + 1, fila[-1][1]))
    for x, y in pas:
        g[x][y] = "."
    x, y = pas[-1]
    salida = (x + 1, y) if x + 1 == n - 1 else (x, y + 1) if y + 1 == m - 1 else (x, y - 1)
    g[salida[0]][salida[1]] = "."
    g[pas[a][0]][pas[a][1]] = "A"
    for k in mon:
        g[pas[k][0]][pas[k][1]] = "M"
    return g, len(pas)


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado",
          "5 8\n########\n#M..A..#\n#.#.M#.#\n#M#..#..\n#.######\n", "YES\n5\nRRDDR\n")]

    def add(nombre, desc, filas, esp=None):
        g = [list(f) for f in filas]
        c.append((nombre, desc, entrada(g), esp if esp is not None else respuesta(g)))

    add("b1", "1x1: A ya está en el borde (YES con 0 pasos y camino vacío)", ["A"])
    add("b2", "A en el borde aunque haya un monstruo al lado: escapa sin moverse", ["MA."])
    add("b3", "A y un monstruo a la misma distancia de la única salida: NO (empate pierde)",
        ["##.##", "#...#", "#A#M#", "#####"])
    add("b4", "el monstruo está un paso más lejos de la salida: YES",
        ["##.###", "#....#", "#A##M#", "######"])
    add("b5", "sin monstruos pero A encerrada: NO", ["#####", "#.A.#", "#####"])
    add("b6", "sin monstruos: cualquier camino al borde sirve", ["#####", "#...#", "#.A..", "#####"])
    add("b7", "monstruo encerrado que no puede salir de su pieza", ["#####", "#M#A.", "#####"])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", al_azar(r, r.randint(4, 9), r.randint(4, 9), 0.25, 0.05))
    g, L = serpiente(MAXN, MAXN, 1, [0])
    add("g1", "1000x1000 serpiente con un monstruo pegado detrás: YES con ~5·10^5 pasos", g, "YES\n")
    g, L = serpiente(MAXN, MAXN, 0, [L - 2])
    add("g2", "1000x1000 serpiente con un monstruo cerca de la salida: NO", g, "NO\n")
    while True:
        g = al_azar(r, MAXN, MAXN, 0.25, 0.0)
        for f in g:
            for j, ch in enumerate(f):
                if ch == "A":
                    f[j] = "."
        g[MAXN // 2][MAXN // 2] = "A"
        for _ in range(30):
            x, y = r.randrange(MAXN), r.randrange(MAXN)
            if g[x][y] == ".":
                g[x][y] = "M"
        if respuesta(g) == "YES\n":
            break
    add("g3", "1000x1000 con 25% de paredes, A al centro y 30 monstruos: YES", g)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
