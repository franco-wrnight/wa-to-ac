"""CSES 1690 — Hamiltonian Flights: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap19/hamiltonian-flights \
        soluciones/verano/cap19/hamiltonian-flights/brute.py \
        soluciones/verano/cap19/hamiltonian-flights/gen.py
"""
import math
import random
import sys

TITULO = "Hamiltonian Flights"
URL = "https://cses.fi/problemset/task/1690"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 20
MOD = 10**9 + 7


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    n, m = _enteros(lineas[0])
    assert 2 <= n <= MAXN, f"n = {n} fuera de [2, 20]"
    assert 1 <= m <= n * n, f"m = {m} fuera de [1, n^2]"
    assert len(lineas) == m + 2, f"se esperaban {m} vuelos"
    for ln in lineas[1:-1]:
        a, b = _enteros(ln)
        assert 1 <= a <= n and 1 <= b <= n, f"vuelo fuera de rango: {ln!r}"


def entrada(n, E):
    return f"{n} {len(E)}\n" + "".join(f"{a} {b}\n" for a, b in E)


def respuesta_numpy(n, E):
    """DP sobre subconjuntos vectorizada con numpy, por capas de popcount (otra implementación):
    dp[mask, v] para máscaras que contienen al nodo 0."""
    import numpy as np
    N = 1 << n
    dp = np.zeros((N, n), dtype=np.int64)
    dp[1, 0] = 1
    masks = np.arange(N, dtype=np.int64)
    pc = np.array([bin(x).count("1") for x in range(N)])
    for capa in range(1, n):
        M = masks[(pc == capa) & ((masks & 1) == 1)]
        for a, b in E:
            u, v = a - 1, b - 1
            sel = M[((M >> u) & 1 == 1) & ((M >> v) & 1 == 0)]
            if len(sel):
                dp[sel | (1 << v), v] = (dp[sel | (1 << v), v] + dp[sel, u]) % MOD
    return f"{int(dp[N - 1, n - 1])}\n"


def vuelos(r, n, m, lazos=False):
    todas = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if lazos or a != b]
    E = r.sample(todas, min(m, len(todas)))
    r.shuffle(E)
    return E


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(2, 7)
    if r.random() < 0.2:  # con vuelos repetidos y lazos (m <= n^2 los permite)
        E = [(r.randint(1, n), r.randint(1, n)) for _ in range(r.randint(1, n * n))]
        return entrada(n, E)
    return entrada(n, vuelos(r, n, r.randint(1, n * (n - 1)), lazos=r.random() < 0.3))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 6\n1 2\n1 3\n2 3\n3 2\n2 4\n3 4\n", "2\n")]

    def add(nombre, desc, n, E, esp=None):
        c.append((nombre, desc, entrada(n, E), esp))

    add("b1", "n = 2 con el vuelo 1 → 2", 2, [(1, 2)], "1\n")
    add("b2", "n = 2 con el vuelo al revés: 0", 2, [(2, 1)], "0\n")
    add("b3", "camino que pasa por n antes de terminar no cuenta", 3, [(1, 3), (3, 2), (2, 3)], "0\n")
    add("b4", "vuelos repetidos: cada uno es una ruta distinta", 3, [(1, 2), (1, 2), (2, 3)], "2\n")
    add("b5", "lazos (a = a) no sirven", 3, [(1, 1), (2, 2), (1, 2), (2, 3), (3, 3)], "1\n")
    for k in range(1, 5):
        n = r.randint(5, 8)
        add(f"r{k}", "chico al azar", n, vuelos(r, n, r.randint(n, n * (n - 1))))
    n = MAXN
    E = vuelos(r, n, n * (n - 1))
    add("g1", "n = 20 completo (380 vuelos): 18! rutas, no cabe en int",
        n, E, f"{math.factorial(18) % MOD}\n")
    E = vuelos(r, n, n * n, lazos=True)
    add("g2", "n = 20, m = 400 = n^2 (con lazos): 18! rutas", n, E, f"{math.factorial(18) % MOD}\n")
    E = vuelos(r, n, 200)
    add("g3", "n = 20 con 200 vuelos al azar", n, E, respuesta_numpy(n, E))
    E = [(i, i + 1) for i in range(1, n)] + [(i, j) for i in range(1, n + 1) for j in range(1, i)]
    r.shuffle(E)
    add("g4", "n = 20: solo hacia atrás más la cadena 1→2→…→20: exactamente 1 ruta", n, E, "1\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
