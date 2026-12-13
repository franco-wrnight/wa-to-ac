"""Codeforces 448D — Multiplication Table: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap06/multiplication-table \
        soluciones/verano/cap06/multiplication-table/brute.py \
        soluciones/verano/cap06/multiplication-table/gen.py
"""
import random
import sys

TITULO = "Multiplication Table"
URL = "https://codeforces.com/problemset/problem/448/D"
TL = 1.0  # segundos
ML = 256  # MB

MAXN = 5 * 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    n, m, k = _enteros(lineas[0])
    assert 1 <= n <= MAXN and 1 <= m <= MAXN, f"n = {n} o m = {m} fuera de [1, 5·10^5]"
    assert 1 <= k <= n * m, f"k = {k} fuera de [1, n·m]"


def respuesta(n, m, k):
    """Binaria con enteros de Python; cuenta por filas (lento pero sin overflow)."""
    def cuantos(x):
        lleno = min(n, x // m)  # filas i con x/i >= m aportan m completas
        return lleno * m + sum(x // i for i in range(lleno + 1, min(n, x) + 1))
    lo, hi = 0, n * m
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if cuantos(mid) >= k:
            hi = mid
        else:
            lo = mid
    return f"{hi}\n"


def aleatorio(r):
    """Input al azar para el stress test (tabla chica: la fuerza bruta la arma entera)."""
    n, m = r.randint(1, 30), r.randint(1, 30)
    return f"{n} {m} {r.randint(1, n * m)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "2 2 2\n", "2\n"),
         ("ex2", "ejemplo 2 del enunciado", "2 3 4\n", "3\n"),
         ("ex3", "ejemplo 3 del enunciado", "1 10 5\n", "5\n")]

    def add(nombre, desc, n, m, k, esp=None):
        c.append((nombre, desc, f"{n} {m} {k}\n", esp if esp is not None else respuesta(n, m, k)))

    N = MAXN
    add("b1", "n = m = k = 1", 1, 1, 1, "1\n")
    add("b2", "k = n·m: el máximo de la tabla", 7, 5, 35, "35\n")
    add("b3", "una sola columna (m = 1): la respuesta es k", 9, 1, 6, "6\n")
    add("b4", "valores repetidos: en 6×6 el 6 aparece 4 veces", 6, 6, 12)
    for i in range(1, 5):
        n, m = r.randint(1, 40), r.randint(1, 40)
        add(f"r{i}", "chico al azar", n, m, r.randint(1, n * m))
    add("g1", "n = m = 5·10^5, k = n·m: respuesta 2.5·10^11 (no cabe en int)", N, N, N * N,
        f"{N * N}\n")
    add("g2", "n = m = 5·10^5, k = n·m - 3: el (n-1)^2, justo debajo de los dos n·(n-1)",
        N, N, N * N - 3, f"{(N - 1) ** 2}\n")
    add("g3", "n = m = 5·10^5, k al azar", N, N, r.randint(1, N * N))
    add("g4", "n = 1, m = 5·10^5, k = m", 1, N, N, f"{N}\n")
    add("g5", "n = 5·10^5, m = 1, k = 1", N, 1, 1, "1\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
