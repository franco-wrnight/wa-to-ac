"""CSES 1746 — Array Description: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap11/array-description soluciones/verano/cap11/array-description/brute.py \
        soluciones/verano/cap11/array-description/gen.py
"""
import random
import sys

TITULO = "Array Description"
URL = "https://cses.fi/problemset/task/1746"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**5
MAXM = 100
MOD = 10**9 + 7


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    n, m = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^5]"
    assert 1 <= m <= MAXM, f"m = {m} fuera de [1, 100]"
    xs = _enteros(lineas[1])
    assert len(xs) == n, f"se esperaban {n} números y hay {len(xs)}"
    assert all(0 <= x <= m for x in xs), "x_i fuera de [0, m]"


def entrada(m, xs):
    return f"{len(xs)} {m}\n{' '.join(map(str, xs))}\n"


def respuesta(m, xs):
    """DP con enteros de Python (sin overflow posible), reduciendo módulo en cada paso."""
    dp = [0] + [1 if xs[0] in (0, v) else 0 for v in range(1, m + 1)] + [0]
    for x in xs[1:]:
        dp = [0] + [(dp[v - 1] + dp[v] + dp[v + 1]) % MOD if x in (0, v) else 0 for v in range(1, m + 1)] + [0]
    return f"{sum(dp) % MOD}\n"


def aleatorio(r):
    """Input al azar para el stress test (m^n chico: la fuerza bruta enumera todo)."""
    m = r.randint(1, 5)
    n = r.randint(1, {1: 8, 2: 8, 3: 6, 4: 5, 5: 5}[m])
    p0 = r.choice([0.3, 0.7, 1.0])
    return entrada(m, [0 if r.random() < p0 else r.randint(1, m) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3 5\n2 0 2\n", "3\n")]

    def add(nombre, desc, m, xs, conocida=True):
        c.append((nombre, desc, entrada(m, xs), respuesta(m, xs) if conocida else None))

    add("b1", "n = 1 desconocido: m formas", 1, [0])
    add("b2", "n = 1 conocido", 100, [57])
    add("b3", "n = 1, m = 100 desconocido", 100, [0])
    add("b4", "dos conocidos que difieren en 2: 0 formas", 5, [1, 3])
    add("b5", "conocidos imposibles de unir a la distancia dada", 10, [1, 0, 0, 5])
    add("b6", "m = 1: una sola forma", 1, [0, 1, 0, 0, 1])
    add("b7", "todo conocido y válido", 4, [1, 2, 2, 3, 4, 3])
    add("b8", "bordes 1 y m conocidos", 3, [0, 1, 0, 0, 3, 0])
    for k in range(1, 5):
        m = r.randint(2, 10)
        n = r.randint(3, 30)
        add(f"r{k}", "chico al azar", m, [r.choice([0, 0, r.randint(1, m)]) for _ in range(n)])
    add("g1", "n = 10^5, m = 100, todo desconocido (el número crece mucho: módulo)", MAXM, [0] * MAXN)
    xs = [0] * MAXN
    for i in range(0, MAXN, 1000):
        xs[i] = r.randint(1, MAXM)
    # que los conocidos sean alcanzables entre sí: cada 1000 posiciones cualquier salto <= 99 sirve
    add("g2", "n = 10^5, m = 100, un valor conocido cada 1000 posiciones", MAXM, xs)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
