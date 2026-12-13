"""AtCoder EDPC A — Frog 1: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap11/frog-1 soluciones/verano/cap11/frog-1/brute.py \
        soluciones/verano/cap11/frog-1/gen.py
"""
import random
import sys

TITULO = "Frog 1"
URL = "https://atcoder.jp/contests/dp/tasks/dp_a"
TL = 2.0  # segundos
ML = 1024  # MB

MAXN = 10**5
MAXH = 10**4


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 2 <= n <= MAXN, f"N = {n} fuera de [2, 10^5]"
    h = _enteros(lineas[1])
    assert len(h) == n, f"se esperaban {n} alturas y hay {len(h)}"
    assert all(1 <= x <= MAXH for x in h), "h_i fuera de [1, 10^4]"


def entrada(h):
    return f"{len(h)}\n{' '.join(map(str, h))}\n"


def respuesta(h):
    """DP hacia adelante ("empujar") con enteros de Python; la referencia "tira" hacia atrás."""
    INF = float("inf")
    dp = [0] + [INF] * (len(h) - 1)
    for i in range(len(h)):
        for j in (i + 1, i + 2):
            if j < len(h):
                dp[j] = min(dp[j], dp[i] + abs(h[i] - h[j]))
    return f"{dp[-1]}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(2, 14)
    top = r.choice([3, 50, MAXH])
    return entrada([r.randint(1, top) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "4\n10 30 40 20\n", "30\n"),
         ("ex2", "ejemplo 2 del enunciado", "2\n10 10\n", "0\n"),
         ("ex3", "ejemplo 3 del enunciado", "6\n30 10 60 10 60 50\n", "40\n")]

    def add(nombre, desc, h):
        c.append((nombre, desc, entrada(h), respuesta(h)))

    add("b1", "N = 2 con la diferencia máxima", [1, MAXH])
    add("b2", "N = 3: conviene saltar de a 2 directo", [1, MAXH, 1])
    add("b3", "alternado alto/bajo: siempre saltar de a 2", [1, MAXH] * 5 + [1])
    add("b4", "creciente: cualquier camino cuesta lo mismo", list(range(1, 12)))
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", [r.randint(1, 100) for _ in range(r.randint(5, 30))])
    add("g1", "N = 10^5 al azar", [r.randint(1, MAXH) for _ in range(MAXN)])
    add("g2", "N = 10^5, 1 y 10^4 en bloques de 3 (costo total ~3·10^8)",
        [MAXH if (i // 3) % 2 else 1 for i in range(MAXN)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
