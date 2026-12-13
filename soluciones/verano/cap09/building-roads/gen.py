"""CSES 1666 — Building Roads: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap09/building-roads soluciones/verano/cap09/building-roads/brute.py \
        soluciones/verano/cap09/building-roads/gen.py
Varias respuestas válidas: la salida se revisa con checker.py.
"""
import random
import sys

TITULO = "Building Roads"
URL = "https://cses.fi/problemset/task/1666"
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
    n, m = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^5]"
    assert 1 <= m <= MAXM, f"m = {m} fuera de [1, 2·10^5]"
    assert len(lineas) == m + 2, f"se esperaban {m} caminos"
    vistos = set()
    for ln in lineas[1:-1]:
        a, b = _enteros(ln)
        assert 1 <= a <= n and 1 <= b <= n, f"ciudad fuera de [1, n] en {ln!r}"
        assert a != b, f"camino de una ciudad a sí misma: {ln!r}"
        e = (min(a, b), max(a, b))
        assert e not in vistos, f"camino repetido: {ln!r}"
        vistos.add(e)


def entrada(n, aristas):
    return f"{n} {len(aristas)}\n" + "".join(f"{a} {b}\n" for a, b in aristas)


def al_azar(r, n, m):
    """m caminos distintos al azar entre n ciudades (m <= n(n-1)/2)."""
    vistos, out = set(), []
    while len(out) < m:
        a, b = r.randint(1, n), r.randint(1, n)
        if a != b and (min(a, b), max(a, b)) not in vistos:
            vistos.add((min(a, b), max(a, b)))
            out.append((a, b))
    return out


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(2, r.choice([3, 6, 12]))
    m = r.randint(1, min(n * (n - 1) // 2, r.choice([2, n, 2 * n])))
    return entrada(n, al_azar(r, n, m))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 2\n1 2\n3 4\n", "1\n2 3\n")]

    def add(nombre, desc, n, aristas):
        c.append((nombre, desc, entrada(n, aristas), None))

    add("b1", "n = 2 ya conectado: 0 caminos nuevos", 2, [(1, 2)])
    add("b2", "n = 3 con un solo camino: la ciudad 3 queda sola", 3, [(2, 1)])
    add("b3", "la ciudad 1 aislada y el resto conectado", 5, [(2, 3), (3, 4), (4, 5)])
    add("b4", "ciclo completo, 0 caminos nuevos", 6, [(i, i % 6 + 1) for i in range(1, 7)])
    add("b5", "muchas ciudades aisladas y un solo camino", 10, [(7, 3)])
    add("b6", "dos componentes con ciclos dentro", 7, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4), (6, 7)])
    for k in range(1, 5):
        n = r.randint(5, 30)
        add(f"r{k}", "chico al azar", n, al_azar(r, n, r.randint(1, n)))
    add("g1", "n = 10^5, m = 10^5 al azar (varias componentes grandes)", MAXN, al_azar(r, MAXN, MAXN))
    add("g2", "n = 10^5 y un solo camino: 99 998 caminos nuevos", MAXN, [(MAXN, 1)])
    add("g3", "n = 5·10^4, m = 2.5·10^4 al azar (muchas componentes)", MAXN // 2, al_azar(r, MAXN // 2, MAXN // 4))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
