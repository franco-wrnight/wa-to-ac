"""CSES 1723 — Graph Paths I: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap19/graph-paths-i soluciones/verano/cap19/graph-paths-i/brute.py \
        soluciones/verano/cap19/graph-paths-i/gen.py
"""
import random
import sys

TITULO = "Graph Paths I"
URL = "https://cses.fi/problemset/task/1723"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 100
MAXK = 10**9
MOD = 10**9 + 7


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    n, m, k = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 100]"
    assert 1 <= m <= n * (n - 1), f"m = {m} fuera de [1, n(n-1)]"
    assert 1 <= k <= MAXK, f"k = {k} fuera de [1, 10^9]"
    assert len(lineas) == m + 2, f"se esperaban {m} aristas"
    vistas = set()
    for ln in lineas[1:-1]:
        a, b = _enteros(ln)
        assert 1 <= a <= n and 1 <= b <= n, f"arista fuera de rango: {ln!r}"
        # m <= n(n-1) sugiere sin lazos ni repetidas; no las generamos
        assert a != b, f"lazo {ln!r}: no lo generamos"
        assert (a, b) not in vistas, f"arista repetida {ln!r}: no la generamos"
        vistas.add((a, b))


def entrada(n, k, E):
    return f"{n} {len(E)} {k}\n" + "".join(f"{a} {b}\n" for a, b in E)


def respuesta_numpy(n, k, E):
    """Exponenciación de matrices con numpy, partiendo cada entrada en dos mitades de 15 bits
    para que los productos no desborden int64 (implementación aparte de la de ref)."""
    import numpy as np
    A = np.zeros((n, n), dtype=np.int64)
    for a, b in E:
        A[a - 1, b - 1] += 1

    def mul(X, Y):
        X1, X0 = X >> 15, X & 32767
        Y1, Y0 = Y >> 15, Y & 32767
        hi = (X1 @ Y1) % MOD
        mid = (X1 @ Y0 + X0 @ Y1) % MOD
        lo = (X0 @ Y0) % MOD
        return (hi * (1 << 30) % MOD + mid * (1 << 15) % MOD + lo) % MOD

    R = np.eye(n, dtype=np.int64)
    while k:
        if k & 1:
            R = mul(R, A)
        A = mul(A, A)
        k >>= 1
    return f"{int(R[0, n - 1])}\n"


def aristas(r, n, m):
    todas = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b]
    E = r.sample(todas, min(m, len(todas)))
    r.shuffle(E)
    return E


def aleatorio(r):
    """Input al azar para el stress test (k chico: la fuerza bruta avanza paso a paso)."""
    n = r.randint(2, 6)
    return entrada(n, r.randint(1, r.choice([5, 30, 300])), aristas(r, n, r.randint(1, n * (n - 1))))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3 4 8\n1 2\n2 3\n3 1\n3 2\n", "2\n")]

    def add(nombre, desc, n, k, E, esp=None):
        c.append((nombre, desc, entrada(n, k, E), esp))

    add("b1", "n = 2, k = 1 con la arista 1 → 2", 2, 1, [(1, 2)], "1\n")
    add("b2", "n = 2, k = 2: no se puede volver a 2 en 2 pasos", 2, 2, [(1, 2), (2, 1)], "0\n")
    add("b3", "n = 2, k = 10^9 con ida y vuelta: k par da 0", 2, MAXK, [(1, 2), (2, 1)], "0\n")
    add("b4", "n = 2, k = 10^9 - 1 con ida y vuelta: 1 camino", 2, MAXK - 1, [(1, 2), (2, 1)], "1\n")
    add("b5", "1 sin aristas salientes: 0", 3, 5, [(2, 3), (3, 2)], "0\n")
    add("b6", "completo de 3 nodos, k = 30: (2^30 - (-1)^30)/3 caminos (no cabe en int)",
        3, 30, aristas(r, 3, 6), f"{(2**30 - 1) // 3 % MOD}\n")
    for k in range(1, 5):
        n = r.randint(4, 8)
        add(f"r{k}", "chico al azar, k ≤ 200", n, r.randint(1, 200), aristas(r, n, r.randint(n, n * (n - 1))))
    n = MAXN
    E = aristas(r, n, n * (n - 1))
    esp = (pow(n - 1, MAXK, n * MOD) - 1) // n % MOD  # ((n-1)^k - (-1)^k) / n con k par
    add("g1", "completo de 100 nodos, k = 10^9: ((n-1)^k - 1)/n módulo 10^9+7", n, MAXK, E, f"{esp}\n")
    E = [(i, i % n + 1) for i in range(1, n + 1)]
    add("g2", "ciclo 1→2→…→100→1, k = 999 999 999 ≡ 99 (mod 100): 1 camino", n, MAXK - 1, E, "1\n")
    E = aristas(r, n, 2000)
    add("g3", "n = 100 con 2000 aristas al azar, k = 987 654 321", n, 987654321, E,
        respuesta_numpy(n, 987654321, E))
    E = aristas(r, n, 9000)
    k = r.randint(5 * 10**8, MAXK)
    add("g4", "n = 100 con 9000 aristas al azar, k grande al azar", n, k, E, respuesta_numpy(n, k, E))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
