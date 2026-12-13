"""Codeforces 706B — Interesting drink: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap06/interesting-drink soluciones/verano/cap06/interesting-drink/brute.py \
        soluciones/verano/cap06/interesting-drink/gen.py
"""
import bisect
import random
import sys

TITULO = "Interesting drink"
URL = "https://codeforces.com/problemset/problem/706/B"
TL = 2.0  # segundos
ML = 256  # MB

MAXN = 10**5
MAXX = 10**5
MAXQ = 10**5
MAXM = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) >= 4 and lineas[-1] == "", "el input debe terminar en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^5]"
    xs = _enteros(lineas[1])
    assert len(xs) == n, f"se esperaban {n} precios y hay {len(xs)}"
    assert all(1 <= x <= MAXX for x in xs), "hay un x_i fuera de [1, 10^5]"
    (q,) = _enteros(lineas[2])
    assert 1 <= q <= MAXQ, f"q = {q} fuera de [1, 10^5]"
    assert len(lineas) == 3 + q + 1, f"se esperaban {q} líneas de consultas"
    for ln in lineas[3:3 + q]:
        (m,) = _enteros(ln)
        assert 1 <= m <= MAXM, f"m_i = {m} fuera de [1, 10^9]"


def entrada(xs, ms):
    return f"{len(xs)}\n{' '.join(map(str, xs))}\n{len(ms)}\n" + "".join(f"{m}\n" for m in ms)


def respuesta(xs, ms):
    s = sorted(xs)
    return "".join(f"{bisect.bisect_right(s, m)}\n" for m in ms)


def aleatorio(r):
    """Input al azar para el stress test (precios con repetidos y consultas en los bordes)."""
    n = r.randint(1, 10)
    tope = r.choice([5, 20, MAXX])
    xs = [r.randint(1, tope) for _ in range(n)]
    ms = [r.choice([r.randint(1, tope + 2), r.choice(xs), r.choice(xs) - 1 or 1, MAXM])
          for _ in range(r.randint(1, 10))]
    return entrada(xs, ms)


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n3 10 8 6 11\n4\n1\n10\n3\n11\n", "0\n4\n1\n5\n")]

    def add(nombre, desc, xs, ms):
        c.append((nombre, desc, entrada(xs, ms), respuesta(xs, ms)))

    add("b1", "n = 1, q = 1: m justo igual al precio (cuenta: <= m)", [5], [5])
    add("b2", "n = 1: m uno menos que el precio", [5], [4])
    add("b3", "precios repetidos: m igual al repetido cuenta todas sus copias", [2, 2, 2, 7, 7],
        [1, 2, 6, 7, 8])
    add("b4", "m = 10^9, muy por encima de cualquier precio", [MAXX, 1, MAXX], [MAXM, MAXX, MAXX - 1])
    add("b5", "todos los precios 10^5 y m = 1", [MAXX] * 4, [1, 1])
    for i in range(1, 5):
        xs = [r.randint(1, 30) for _ in range(r.randint(1, 15))]
        add(f"r{i}", "chico al azar", xs, [r.randint(1, 35) for _ in range(r.randint(1, 15))])
    add("g1", "n = q = 10^5 al azar",
        [r.randint(1, MAXX) for _ in range(MAXN)], [r.randint(1, 2 * MAXX) for _ in range(MAXQ)])
    add("g2", "n = q = 10^5, todos los precios iguales; consultas por debajo, justo y arriba",
        [50000] * MAXN, [r.choice([49999, 50000, 50001, MAXM]) for _ in range(MAXQ)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
