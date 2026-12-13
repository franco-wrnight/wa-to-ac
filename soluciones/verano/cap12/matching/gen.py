"""AtCoder EDPC O — Matching: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap12/matching soluciones/verano/cap12/matching/brute.py \
        soluciones/verano/cap12/matching/gen.py
"""
import math
import random
import sys

TITULO = "Matching"
URL = "https://atcoder.jp/contests/dp/tasks/dp_o"
TL = 2.0  # segundos
ML = 1024  # MB

MAXN = 21
MOD = 10**9 + 7


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    x = lineas[0]
    assert x.isdigit() and str(int(x)) == x, f"línea mal escrita: {x[:40]!r}"
    n = int(x)
    assert 1 <= n <= MAXN, f"N = {n} fuera de [1, 21]"
    assert len(lineas) == n + 2, f"se esperaban {n} filas y hay {len(lineas) - 2}"
    for i in range(1, n + 1):
        f = lineas[i].split(" ")
        assert len(f) == n and all(v in ("0", "1") for v in f), f"fila {i}: deben ser {n} ceros o unos"


def entrada(a):
    return f"{len(a)}\n" + "".join(" ".join(map(str, f)) + "\n" for f in a)


def revolver(r, a):
    """Permutar filas y columnas no cambia la cantidad de emparejamientos."""
    n = len(a)
    pf, pc = r.sample(range(n), n), r.sample(range(n), n)
    return [[a[pf[i]][pc[j]] for j in range(n)] for i in range(n)]


def aleatorio(r):
    """Input al azar para el stress test (N chico: la fuerza bruta prueba N! asignaciones)."""
    n = r.randint(1, 7)
    dens = r.choice([0.3, 0.6, 0.9])
    return entrada([[int(r.random() < dens) for _ in range(n)] for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "3\n0 1 1\n1 0 1\n1 1 1\n", "3\n"),
         ("ex2", "ejemplo 2 del enunciado", "4\n0 1 0 0\n0 0 0 1\n1 0 0 0\n0 0 1 0\n", "1\n"),
         ("ex3", "ejemplo 3 del enunciado", "1\n0\n", "0\n")]

    def add(nombre, desc, a, esp=None):
        c.append((nombre, desc, entrada(a), None if esp is None else f"{esp % MOD}\n"))

    add("b1", "N = 1 compatible", [[1]], 1)
    add("b2", "N = 8 todos compatibles: 8!", [[1] * 8 for _ in range(8)], math.factorial(8))
    add("b3", "una mujer que no es compatible con nadie: 0",
        revolver(r, [[1] * 7 + [0] for _ in range(8)]), 0)
    for k in range(1, 4):
        n = r.randint(5, 8)
        add(f"r{k}", "chico al azar", [[int(r.random() < 0.6) for _ in range(n)] for _ in range(n)])
    add("g1", "N = 21 todos compatibles: 21! mod 10^9+7", [[1] * MAXN for _ in range(MAXN)],
        math.factorial(MAXN))
    # bloques de unos de tamaños 8, 7 y 6 en la diagonal, revueltos: 8!·7!·6!
    bl = [0] * 8 + [1] * 7 + [2] * 6
    add("g2", "N = 21, tres bloques de unos revueltos: 8!·7!·6! mod 10^9+7",
        revolver(r, [[int(bl[i] == bl[j]) for j in range(MAXN)] for i in range(MAXN)]),
        math.factorial(8) * math.factorial(7) * math.factorial(6))
    # a[i][j] = 1 si j ≤ i + 1 (Hessenberg de unos): exactamente 2^(N-1) emparejamientos
    add("g3", "N = 21, matriz de Hessenberg de unos revuelta: 2^20",
        revolver(r, [[int(j <= i + 1) for j in range(MAXN)] for i in range(MAXN)]), 2 ** (MAXN - 1))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
