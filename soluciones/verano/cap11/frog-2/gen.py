"""AtCoder EDPC B — Frog 2: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap11/frog-2 soluciones/verano/cap11/frog-2/brute.py \
        soluciones/verano/cap11/frog-2/gen.py
"""
import random
import sys

TITULO = "Frog 2"
URL = "https://atcoder.jp/contests/dp/tasks/dp_b"
TL = 2.0  # segundos
ML = 1024  # MB

MAXN = 10**5
MAXK = 100
MAXH = 10**4


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    n, k = _enteros(lineas[0])
    assert 2 <= n <= MAXN, f"N = {n} fuera de [2, 10^5]"
    assert 1 <= k <= MAXK, f"K = {k} fuera de [1, 100]"
    h = _enteros(lineas[1])
    assert len(h) == n, f"se esperaban {n} alturas y hay {len(h)}"
    assert all(1 <= x <= MAXH for x in h), "h_i fuera de [1, 10^4]"


def entrada(k, h):
    return f"{len(h)} {k}\n{' '.join(map(str, h))}\n"


def respuesta(k, h):
    """DP hacia adelante ("empujar") con enteros de Python; la referencia "tira" hacia atrás."""
    n = len(h)
    INF = float("inf")
    dp = [0] + [INF] * (n - 1)
    for i in range(n):
        di, hi = dp[i], h[i]
        for j in range(i + 1, min(n, i + k + 1)):
            v = di + abs(hi - h[j])
            if v < dp[j]:
                dp[j] = v
    return f"{dp[-1]}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(2, 11)
    top = r.choice([3, 50, MAXH])
    return entrada(r.randint(1, r.choice([2, 4, MAXK])), [r.randint(1, top) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "5 3\n10 30 40 50 20\n", "30\n"),
         ("ex2", "ejemplo 2 del enunciado", "3 1\n10 20 10\n", "20\n"),
         ("ex3", "ejemplo 3 del enunciado", "2 100\n10 10\n", "0\n"),
         ("ex4", "ejemplo 4 del enunciado", "10 4\n40 10 20 70 80 10 20 70 80 60\n", "40\n")]

    def add(nombre, desc, k, h):
        c.append((nombre, desc, entrada(k, h), respuesta(k, h)))

    add("b1", "K = 1: un solo camino posible", 1, [1, MAXH, 1, MAXH, 1])
    add("b2", "K = 100 > N: de un salto a la última", MAXK, [5, MAXH, MAXH, 1, 5])
    add("b3", "N = 2, K = 1", 1, [MAXH, 1])
    add("b4", "K = N - 1: la mejor ruta usa piedras intermedias", 5, [1, 3, 5, 7, 9, 11])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", r.randint(1, 6), [r.randint(1, 100) for _ in range(r.randint(5, 25))])
    add("g1", "N = 10^5, K = 100 al azar (N·K = 10^7)", MAXK, [r.randint(1, MAXH) for _ in range(MAXN)])
    add("g2", "N = 10^5, K = 1: el costo es la suma de todas las diferencias (~10^9)", 1,
        [MAXH if i % 2 else 1 for i in range(MAXN)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
