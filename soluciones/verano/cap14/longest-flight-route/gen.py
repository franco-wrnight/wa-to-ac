"""CSES 1680 — Longest Flight Route: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap14/longest-flight-route \
        soluciones/verano/cap14/longest-flight-route/brute.py \
        soluciones/verano/cap14/longest-flight-route/gen.py
Hay varias rutas válidas: ./cses test usa checker.py.
"""
import random
import sys

TITULO = "Longest Flight Route"
URL = "https://cses.fi/problemset/task/1680"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**5
MAXM = 2 * 10**5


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
    grado = [0] * (n + 1)
    for i in range(1, m + 1):
        e = _enteros(lineas[i])
        assert len(e) == 2, f"línea {i + 1}: se esperaban 2 números"
        a, b = e
        assert 1 <= a <= n and 1 <= b <= n, f"línea {i + 1}: ciudad fuera de [1, n]"
        adj[a].append(b)
        grado[b] += 1
    orden = [v for v in range(1, n + 1) if grado[v] == 0]
    for u in orden:
        for v in adj[u]:
            grado[v] -= 1
            if grado[v] == 0:
                orden.append(v)
    assert len(orden) == n, "el enunciado garantiza que no hay ciclos dirigidos"


def entrada(n, E):
    return f"{n} {len(E)}\n" + "".join(f"{a} {b}\n" for a, b in E)


def ruta(c):
    return f"{len(c)}\n{' '.join(map(str, c))}\n"


def dag(r, n, m, pos):
    """m vuelos al azar que respetan el orden pos (pos[v] = lugar de v en un orden topológico)."""
    por_pos = sorted(range(1, n + 1), key=lambda v: pos[v])
    E = []
    for _ in range(m):
        i, j = sorted(r.sample(range(n), 2))
        E.append((por_pos[i], por_pos[j]))
    return E


def aleatorio(r):
    """Input al azar para el stress test (DAG chicos con etiquetas revueltas)."""
    n = r.randint(2, 7)
    orden = r.sample(range(1, n + 1), n)
    pos = {v: i for i, v in enumerate(orden)}
    return entrada(n, dag(r, n, r.randint(1, r.choice([4, 10, 18])), pos))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5 5\n1 2\n2 5\n1 3\n3 4\n4 5\n", "4\n1 3 4 5\n")]

    def add(nombre, desc, n, E, esp=None):
        c.append((nombre, desc, entrada(n, E), esp))

    add("b1", "n = 2 con el vuelo directo", 2, [(1, 2)], ruta([1, 2]))
    add("b2", "n = 2 con el vuelo al revés: IMPOSSIBLE", 2, [(2, 1)], "IMPOSSIBLE\n")
    add("b3", "vuelos repetidos", 3, [(1, 2), (1, 2), (2, 3), (1, 3)], ruta([1, 2, 3]))
    add("b4", "el camino más largo del grafo no empieza en 1 (no sirve)", 6,
        [(2, 3), (3, 4), (4, 5), (5, 6), (1, 6)], ruta([1, 6]))
    add("b5", "nodos antes de 1 en el orden topológico, que apuntan a la ruta", 5,
        [(5, 1), (2, 3), (3, 5), (1, 4), (2, 4)], "IMPOSSIBLE\n")
    add("b6", "nodos inalcanzables desde 1 con más grado de entrada", 5,
        [(1, 3), (2, 3), (3, 5), (2, 4), (4, 5)], ruta([1, 3, 5]))
    for k in range(1, 5):
        n = r.randint(5, 8)
        orden = [1] + r.sample(range(2, n), n - 2) + [n]
        pos = {v: i for i, v in enumerate(orden)}
        add(f"r{k}", "chico al azar", n, dag(r, n, r.randint(n, 2 * n), pos))
    # cadena 1 → 2 → ... → n por etiquetas revueltas, más atajos al azar: respuesta n ciudades
    n = MAXN
    orden = [1] + r.sample(range(2, n), n - 2) + [n]
    pos = {v: i for i, v in enumerate(orden)}
    E = list(zip(orden, orden[1:])) + dag(r, n, 50000, pos)
    r.shuffle(E)
    add("g1", "n = 10^5: una ruta que pasa por todas las ciudades, escondida entre atajos", n, E, ruta(orden))
    # DAG grande al azar sin vuelos hacia n: IMPOSSIBLE
    orden = r.sample(range(1, n + 1), n)
    pos = {v: i for i, v in enumerate(orden)}
    E = [e for e in dag(r, n, 60000, pos) if e[1] != n]
    add("g2", "n = 10^5, DAG al azar sin vuelos que lleguen a n: IMPOSSIBLE", n, E, "IMPOSSIBLE\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
