"""CSES 2194 — Minimum Euclidean Distance: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap18/minimum-euclidean-distance \
        soluciones/verano/cap18/minimum-euclidean-distance/brute.py \
        soluciones/verano/cap18/minimum-euclidean-distance/gen.py
"""
import random
import sys

TITULO = "Minimum Euclidean Distance"
URL = "https://cses.fi/problemset/task/2194"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXC = 10**9


def _entero(x):
    assert x == str(int(x)) and x != "-0", f"entero mal escrito: {x[:20]!r}"
    return int(x)


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    assert lineas[0].isdigit(), f"n mal escrito: {lineas[0]!r}"
    n = _entero(lineas[0])
    assert 2 <= n <= MAXN, f"n = {n} fuera de [2, 2·10^5]"
    assert len(lineas) == n + 2, f"se esperaban {n} puntos"
    P = set()
    for ln in lineas[1:-1]:
        t = ln.split(" ")
        assert len(t) == 2, f"línea mal escrita: {ln!r}"
        x, y = map(_entero, t)
        assert -MAXC <= x <= MAXC and -MAXC <= y <= MAXC, "coordenada fuera de [-10^9, 10^9]"
        P.add((x, y))
    assert len(P) == n, "hay puntos repetidos"


def entrada(P):
    return f"{len(P)}\n" + "".join(f"{x} {y}\n" for x, y in P)


def respuesta(P):
    """Ordena por x y compara cada punto con los siguientes mientras dx^2 < mejor
    (poda obviamente correcta; rápida en puntos al azar). Enteros de Python."""
    Q = sorted(P)
    best = None
    for i in range(len(Q)):
        xi, yi = Q[i]
        for j in range(i + 1, len(Q)):
            dx = Q[j][0] - xi
            if best is not None and dx * dx >= best:
                break
            d = dx * dx + (Q[j][1] - yi) ** 2
            if best is None or d < best:
                best = d
    return f"{best}\n"


def distintos(r, n, R, Ry=None):
    Ry = R if Ry is None else Ry
    P = set()
    while len(P) < n:
        P.add((r.randint(-R, R), r.randint(-Ry, Ry)))
    P = list(P)
    r.shuffle(P)
    return P


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(2, r.choice([3, 10, 40]))
    R = r.choice([n, 10, 1000, MAXC])
    return entrada(distintos(r, n, max(R, 4)))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4\n2 1\n4 4\n1 2\n6 3\n", "2\n")]

    def add(nombre, desc, P, esp=None):
        c.append((nombre, desc, entrada(P), esp or respuesta(P)))

    M = MAXC
    add("b1", "n = 2 en esquinas opuestas: d^2 = 8·10^18 (cabe justo en long long)", [(-M, -M), (M, M)])
    add("b2", "n = 2 vecinos", [(0, 0), (0, 1)])
    add("b3", "todos en la misma x", [(5, y) for y in (0, 10, 13, 30, 31 + 7)])
    add("b4", "todos en la misma y", [(x, -7) for x in (100, -100, 3, 50, 9)])
    add("b5", "puntos lejanos en x pero el par mínimo cruza la ventana", [(0, 0), (3, 100), (1000, 0), (1003, 4)])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", distintos(r, r.randint(5, 50), 100))
    add("g1", "n = 8·10^4 al azar con coordenadas hasta 10^9", distintos(r, 80000, M))
    P = [(5 * x - 10**6, 7 * y - 10**6) for x in range(200) for y in range(200)]
    P.pop()
    i = r.randrange(len(P))
    P.append((P[i][0] + 1, P[i][1] + 2))
    r.shuffle(P)
    add("g2", "grilla 200x200 (paso 5x7) con un punto plantado a distancia^2 5", P, "5\n")
    P = [(0, 3 * y) for y in range(80000 - 1)] + [(1, 3 * 777 + 1)]
    r.shuffle(P)
    add("g3", "n = 8·10^4 casi todos en la recta x = 0 (rompe el barrido sin set por y)", P, "2\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
