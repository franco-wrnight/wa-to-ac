"""CSES 1085 — Array Division: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap06/array-division soluciones/verano/cap06/array-division/brute.py \
        soluciones/verano/cap06/array-division/gen.py
"""
import random
import sys

TITULO = "Array Division"
URL = "https://cses.fi/problemset/task/1085"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXX = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    n, k = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert 1 <= k <= n, f"k = {k} fuera de [1, n]"
    xs = _enteros(lineas[1])
    assert len(xs) == n, f"se esperaban {n} números y hay {len(xs)}"
    assert all(1 <= x <= MAXX for x in xs), "hay un x_i fuera de [1, 10^9]"


def entrada(k, xs):
    return f"{len(xs)} {k}\n{' '.join(map(str, xs))}\n"


def respuesta(k, xs):
    """Binaria + greedy con enteros de Python (sin overflow posible)."""
    def partes(S):
        cnt, cur = 1, 0
        for v in xs:
            if cur + v > S:
                cnt, cur = cnt + 1, 0
            cur += v
        return cnt
    lo, hi = max(xs) - 1, sum(xs)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if partes(m) <= k:
            hi = m
        else:
            lo = m
    return f"{hi}\n"


def aleatorio(r):
    """Input al azar para el stress test (n chico: la fuerza bruta prueba todos los cortes)."""
    n = r.randint(1, 10)
    tope = r.choice([3, 10, 100, MAXX])
    return entrada(r.randint(1, n), [r.randint(1, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5 3\n2 4 7 3 5\n", "8\n")]

    def add(nombre, desc, k, xs, esp=None):
        c.append((nombre, desc, entrada(k, xs), esp if esp is not None else respuesta(k, xs)))

    add("b1", "n = 1, k = 1", 1, [7], "7\n")
    add("b2", "k = 1: la respuesta es la suma total", 1, [3, 1, 4, 1, 5], "14\n")
    add("b3", "k = n: la respuesta es el máximo", 5, [3, 1, 4, 1, 5], "5\n")
    add("b4", "un elemento enorme domina: la respuesta es él aunque sobren partes", 3,
        [1, 1, MAXX, 1, 1], f"{MAXX}\n")
    add("b5", "todos iguales: 7 elementos en 3 partes -> 3 por parte", 3, [5] * 7, "15\n")
    add("b6", "k = 1 con 5 valores 10^9: la suma 5·10^9 no cabe en int", 1, [MAXX] * 5,
        f"{5 * MAXX}\n")
    add("b7", "k = 2 con 3 valores 10^9: la respuesta 2·10^9 no cabe en int", 2, [MAXX] * 3,
        f"{2 * MAXX}\n")
    for i in range(1, 6):
        n = r.randint(2, 10)
        add(f"r{i}", "chico al azar", r.randint(1, n), [r.randint(1, 20) for _ in range(n)])
    add("g1", "n = 2·10^5 con valores hasta 10^4, k al azar", r.randint(1, 1000),
        [r.randint(1, 10**4) for _ in range(MAXN)])
    add("g2", "n = 2·10^5 valores 10^9, k = 1: respuesta 2·10^14", 1, [MAXX] * MAXN,
        f"{MAXN * MAXX}\n")
    add("g3", "n = 2·10^4 valores 10^9, k = 3: respuesta ceil(n/3)·10^9", 3, [MAXX] * 20000,
        f"{-(-20000 // 3) * MAXX}\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
