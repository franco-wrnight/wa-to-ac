"""Codeforces 1167C — News Distribution: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap09/news-distribution soluciones/verano/cap09/news-distribution/brute.py \
        soluciones/verano/cap09/news-distribution/gen.py
"""
import random
import sys

TITULO = "News Distribution"
URL = "https://codeforces.com/problemset/problem/1167/C"
TL = 2.0  # segundos
ML = 256  # MB

MAXN = 5 * 10**5
MAXSUMA = 5 * 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    n, m = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 5·10^5]"
    assert 1 <= m <= MAXN, f"m = {m} fuera de [1, 5·10^5]"
    assert len(lineas) == m + 2, f"se esperaban {m} grupos"
    suma = 0
    for ln in lineas[1:-1]:
        k, *xs = _enteros(ln)
        assert 0 <= k <= n, f"k_i = {k} fuera de [0, n]"
        assert len(xs) == k, f"el grupo dice k = {k} y trae {len(xs)} usuarios"
        assert all(1 <= x <= n for x in xs), "usuario fuera de [1, n]"
        assert len(set(xs)) == k, "usuario repetido dentro de un grupo"
        suma += k
    assert suma <= MAXSUMA, f"la suma de los k_i es {suma} > 5·10^5"


def entrada(n, grupos):
    return f"{n} {len(grupos)}\n" + "".join(" ".join(map(str, [len(g), *g])) + "\n" for g in grupos)


def respuesta(n, grupos):
    """Con un BFS por componente sobre el grafo usuarios–grupos (otra idea que la brute)."""
    de = [[] for _ in range(n + 1)]
    for gi, g in enumerate(grupos):
        for x in g:
            de[x].append(gi)
    comp = [0] * (n + 1)
    usado = [False] * len(grupos)
    tam = {}
    for s in range(1, n + 1):
        if comp[s]:
            continue
        comp[s] = s
        cola = [s]
        for u in cola:
            for gi in de[u]:
                if not usado[gi]:
                    usado[gi] = True
                    for v in grupos[gi]:
                        if not comp[v]:
                            comp[v] = s
                            cola.append(v)
        tam[s] = len(cola)
    return " ".join(str(tam[comp[v]]) for v in range(1, n + 1)) + "\n"


def grupos_azar(r, n, m, kmax):
    return [r.sample(range(1, n + 1), r.randint(0, min(n, kmax))) for _ in range(m)]


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 8, 15]))
    m = r.randint(1, 6)
    return entrada(n, grupos_azar(r, n, m, r.choice([1, 3, n])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "7 5\n3 2 5 4\n0\n2 1 2\n1 1\n2 6 7\n", "4 4 1 4 4 2 2\n")]

    def add(nombre, desc, n, grupos, conocida=False):
        c.append((nombre, desc, entrada(n, grupos), respuesta(n, grupos) if conocida else None))

    add("b1", "n = 1, m = 1 con un grupo vacío", 1, [[]])
    add("b2", "n = 1, el único usuario en su grupo", 1, [[1]])
    add("b3", "puros grupos vacíos: cada uno se entera solo", 5, [[], [], []])
    add("b4", "un grupo con todos", 6, [[3, 1, 6, 2, 5, 4]])
    add("b5", "grupos que se encadenan por un usuario en común", 8, [[1, 2], [2, 3], [4, 5], [3, 4], [7]])
    for k in range(1, 5):
        n = r.randint(5, 40)
        add(f"r{k}", "chico al azar", n, grupos_azar(r, n, r.randint(1, 10), r.choice([2, 4, n])))
    n = MAXN
    g = [[] for _ in range(10**5)]
    g[r.randrange(len(g))] = r.sample(range(1, n + 1), 5 * 10**4)
    add("g1", "n = 5·10^5 (el máximo), 10^5 grupos: uno de 5·10^4 y el resto vacíos", n, g, True)
    n = 2 * 10**4
    g = []
    tot = 0
    while tot < 4 * 10**4:
        k = r.randint(0, 4)
        g.append(r.sample(range(1, n + 1), k))
        tot += k
    add("g2", "n = 2·10^4, muchos grupos chicos al azar", n, g, True)
    n = 5 * 10**4 + 1
    orden = list(range(1, n + 1))
    r.shuffle(orden)
    g = [[orden[i], orden[i + 1]] for i in range(n - 1)]
    r.shuffle(g)
    add("g3", "n = 50 001: 50 000 grupos de a dos, en desorden, que forman un solo camino",
        n, g, True)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
