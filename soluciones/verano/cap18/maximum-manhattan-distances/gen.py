"""CSES 3410 — Maximum Manhattan Distances: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap18/maximum-manhattan-distances \
        soluciones/verano/cap18/maximum-manhattan-distances/brute.py \
        soluciones/verano/cap18/maximum-manhattan-distances/gen.py
"""
import random
import sys

TITULO = "Maximum Manhattan Distances"
URL = "https://cses.fi/problemset/task/3410"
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
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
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
    """Mismo truco de rotación, en Python con enteros sin límite (confirma que no hay overflow)."""
    res = []
    mnu = mxu = mnv = mxv = None
    for x, y in P:
        u, v = x + y, x - y
        if mnu is None:
            mnu = mxu = u
            mnv = mxv = v
        mnu, mxu, mnv, mxv = min(mnu, u), max(mxu, u), min(mnv, v), max(mxv, v)
        res.append(max(mxu - mnu, mxv - mnv))
    return "".join(f"{v}\n" for v in res)


def distintos(r, n, R):
    P = set()
    while len(P) < n:
        P.add((r.randint(-R, R), r.randint(-R, R)))
    P = list(P)
    r.shuffle(P)
    return P


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 10, 40]))
    return entrada(distintos(r, n, r.choice([5, 100, MAXC])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n1 1\n3 2\n2 4\n2 1\n4 5\n", "0\n3\n4\n4\n7\n")]

    def add(nombre, desc, P):
        c.append((nombre, desc, entrada(P), respuesta(P)))

    M = MAXC
    add("b1", "n = 1: la respuesta es 0", [(M, -M)])
    add("b2", "esquinas opuestas: 4·10^9 no cabe en int", [(-M, -M), (M, M), (M, -M), (-M, M)])
    add("b3", "la otra diagonal (solo x - y la detecta)", [(-M, M), (M, -M)])
    add("b4", "puntos en una recta horizontal", [(x, 0) for x in (0, 5, -3, 2, 10, -10)])
    add("b5", "el máximo no cambia al agregar puntos interiores", [(0, 0), (10, 10), (5, 5), (3, 7), (1, 1)])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", distintos(r, r.randint(5, 30), 50))
    add("g1", "n = 7·10^4 al azar con coordenadas hasta 10^9", distintos(r, 70000, M))
    P = distintos(r, 20000 - 2, 10**6) + [(-M, -M), (M, M)]
    add("g2", "n = 2·10^4 chicos y las esquinas al final (4·10^9)", P)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
