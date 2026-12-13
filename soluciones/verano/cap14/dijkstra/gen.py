"""Codeforces 20C — Dijkstra?: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap14/dijkstra soluciones/verano/cap14/dijkstra/brute.py \
        soluciones/verano/cap14/dijkstra/gen.py
Hay varios caminos más cortos válidos: ./cses test usa checker.py.
"""
import random
import sys

TITULO = "Dijkstra?"
URL = "https://codeforces.com/problemset/problem/20/C"
TL = 1.0  # segundos
ML = 64  # MB

MAXN = 10**5
MAXM = 10**5
MAXW = 10**6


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
    assert 0 <= m <= MAXM, f"m = {m} fuera de [0, 10^5]"
    assert len(lineas) == m + 2, f"se esperaban {m} aristas y hay {len(lineas) - 2}"
    for i in range(1, m + 1):
        e = _enteros(lineas[i])
        assert len(e) == 3, f"línea {i + 1}: se esperaban 3 números"
        a, b, w = e
        assert 1 <= a <= n and 1 <= b <= n, f"línea {i + 1}: vértice fuera de [1, n]"
        assert 1 <= w <= MAXW, f"línea {i + 1}: peso fuera de [1, 10^6]"


def entrada(n, E):
    return f"{n} {len(E)}\n" + "".join(f"{a} {b} {w}\n" for a, b, w in E)


def camino(c):
    return " ".join(map(str, c)) + "\n"


def aleatorio(r):
    """Input al azar para el stress test (grafos chicos, con lazos y aristas repetidas)."""
    n = r.randint(2, 7)
    m = r.randint(0, r.choice([3, 8, 14]))
    tope = r.choice([1, 3, 10, MAXW])
    return entrada(n, [(r.randint(1, n), r.randint(1, n), r.randint(1, tope)) for _ in range(m)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5 6\n1 2 2\n2 5 5\n2 3 4\n1 4 1\n4 3 3\n3 5 1\n", "1 4 3 5\n")]

    def add(nombre, desc, n, E, esp=None):
        c.append((nombre, desc, entrada(n, E), esp))

    add("b1", "m = 0: no hay camino", 2, [], "-1\n")
    add("b2", "n = 2, una arista escrita al revés (no dirigido)", 2, [(2, 1, 5)], "1 2\n")
    add("b3", "lazos y aristas repetidas: usa la más liviana", 3,
        [(1, 1, 1), (1, 2, 9), (2, 1, 2), (2, 3, 4), (3, 3, 1), (3, 2, 1)], "1 2 3\n")
    add("b4", "n en otro componente", 4, [(1, 2, 1), (3, 4, 1)], "-1\n")
    add("b5", "el camino con más aristas es más corto", 4, [(1, 4, 10), (1, 2, 3), (2, 3, 3), (3, 4, 3)],
        "1 2 3 4\n")
    for k in range(1, 6):
        n = r.randint(4, 8)
        add(f"r{k}", "chico al azar", n,
            [(r.randint(1, n), r.randint(1, n), r.randint(1, 10)) for _ in range(r.randint(n, 2 * n))])
    # cadena por todos los vértices con peso 10^6: distancia ~10^11, no cabe en int
    et = [1] + r.sample(range(2, MAXN), MAXN - 2) + [MAXN]
    E = [(a, b, MAXW) for a, b in zip(et, et[1:])]
    k = r.randint(1000, MAXN - 1000)
    E.append((et[k + 2], et[k], MAXW))  # atajo que se salta un vértice: ahorra 10^6
    r.shuffle(E)
    add("g1", "n = m = 10^5: cadena por todos los vértices con pesos 10^6 y un atajo (distancia ~10^11)",
        MAXN, E, camino(et[:k + 1] + et[k + 2:]))
    # grafo al azar entre 1..n-1: n inalcanzable
    E = [(r.randint(1, MAXN - 1), r.randint(1, MAXN - 1), r.randint(1, MAXW)) for _ in range(3 * 10**4)]
    add("g2", "n = 10^5, m = 3·10^4 al azar, pero ninguna arista toca a n: -1", MAXN, E, "-1\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
