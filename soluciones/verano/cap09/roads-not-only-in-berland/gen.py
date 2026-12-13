"""Codeforces 25D — Roads not only in Berland: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap09/roads-not-only-in-berland \
        soluciones/verano/cap09/roads-not-only-in-berland/brute.py \
        soluciones/verano/cap09/roads-not-only-in-berland/gen.py
Varias respuestas válidas: la salida se revisa con checker.py.
"""
import random
import sys

TITULO = "Roads not only in Berland"
URL = "https://codeforces.com/problemset/problem/25/D"
TL = 2.0  # segundos
ML = 256  # MB

MAXN = 1000


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    (n,) = _enteros(lineas[0])
    assert 2 <= n <= MAXN, f"n = {n} fuera de [2, 1000]"
    assert len(lineas) == n + 1, f"se esperaban n - 1 = {n - 1} caminos"
    vistos = set()
    for ln in lineas[1:-1]:
        a, b = _enteros(ln)
        assert 1 <= a <= n and 1 <= b <= n, f"ciudad fuera de [1, n] en {ln!r}"
        assert a != b, f"camino de una ciudad a sí misma: {ln!r}"
        e = (min(a, b), max(a, b))
        assert e not in vistos, f"más de un camino entre el mismo par: {ln!r}"
        vistos.add(e)


def entrada(n, aristas):
    assert len(aristas) == n - 1
    return f"{n}\n" + "".join(f"{a} {b}\n" for a, b in aristas)


def al_azar(r, n):
    """n - 1 caminos distintos al azar."""
    vistos, out = set(), []
    while len(out) < n - 1:
        a, b = r.randint(1, n), r.randint(1, n)
        if a != b and (min(a, b), max(a, b)) not in vistos:
            vistos.add((min(a, b), max(a, b)))
            out.append((a, b))
    return out


def arbol(r, n):
    """Árbol al azar: n - 1 caminos ya conectan todo."""
    orden = list(range(1, n + 1))
    r.shuffle(orden)
    out = [(orden[i], orden[r.randrange(i)]) for i in range(1, n)]
    r.shuffle(out)
    return out


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(2, r.choice([4, 7, 10]))
    return entrada(n, al_azar(r, n) if r.random() < 0.8 else arbol(r, n))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "2\n1 2\n", "0\n"),
         ("ex2", "ejemplo 2 del enunciado", "7\n1 2\n2 3\n3 1\n4 5\n5 6\n6 7\n", "1\n3 1 3 7\n")]

    def add(nombre, desc, n, aristas):
        c.append((nombre, desc, entrada(n, aristas), None))

    add("b1", "n = 3 en línea: ya es un árbol", 3, [(1, 2), (2, 3)])
    add("b2", "triángulo y una ciudad aislada", 4, [(1, 2), (2, 3), (3, 1)])
    add("b3", "clique de 5 (10 caminos) y 6 ciudades aisladas: 6 días", 11,
        [(a, b) for a in range(1, 6) for b in range(a + 1, 6)])
    add("b4", "dos ciclos separados", 8, [(1, 2), (2, 3), (3, 4), (4, 1), (5, 6), (6, 7), (7, 5)])
    for k in range(1, 5):
        n = r.randint(5, 40)
        add(f"r{k}", "chico al azar", n, al_azar(r, n))
    add("g1", "n = 1000 al azar", MAXN, al_azar(r, MAXN))
    k = 45  # clique de 45 ciudades = 990 caminos; las otras 955 quedan aisladas
    cl = [(a, b) for a in range(1, k + 1) for b in range(a + 1, k + 1)]
    cl += [(k + 1 + i, k + 2 + i) for i in range(MAXN - 1 - len(cl))]
    add("g2", "n = 1000: casi todos los caminos en una clique, muchos días", MAXN, cl)
    add("g3", "n = 1000, árbol al azar: 0 días", MAXN, arbol(r, MAXN))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
