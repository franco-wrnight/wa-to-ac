"""AtCoder EDPC I — Coins: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap12/coins soluciones/verano/cap12/coins/brute.py \
        soluciones/verano/cap12/coins/gen.py
La salida es real (error absoluto ≤ 1e-9): ./cses test usa checker.py.
"""
import math
import random
import re
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

TITULO = "Coins"
URL = "https://atcoder.jp/contests/dp/tasks/dp_i"
TL = 2.0  # segundos
ML = 1024  # MB

MAXN = 2999


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    x = lineas[0]
    assert x.isdigit() and str(int(x)) == x, f"línea mal escrita: {x[:40]!r}"
    n = int(x)
    assert 1 <= n <= MAXN and n % 2 == 1, f"N = {n}: debe ser impar y estar en [1, 2999]"
    ps = lineas[1].split(" ")
    assert len(ps) == n, f"se esperaban {n} probabilidades y hay {len(ps)}"
    for p in ps:
        assert re.fullmatch(r"0\.\d\d", p), f"p = {p!r} no tiene la forma 0.dd"
        assert p != "0.00", "p debe ser > 0"


def entrada(cs):
    """cs: probabilidades en centésimas (1..99)."""
    return f"{len(cs)}\n{' '.join(f'0.{c:02d}' for c in cs)}\n"


def _dec(fr, digitos=25):
    getcontext().prec = 60
    return f"{Decimal(fr.numerator) / Decimal(fr.denominator):.{digitos}f}\n"


def todas_iguales(n, c):
    """Exacto: suma binomial con enteros, p = c/100 en las n monedas."""
    num = sum(math.comb(n, k) * c**k * (100 - c) ** (n - k) for k in range(n // 2 + 1, n + 1))
    return _dec(Fraction(num, 100**n))


def con_decimal(cs):
    """La DP de probabilidades en aritmética decimal de 50 dígitos (sin error de double)."""
    getcontext().prec = 50
    dp = [Decimal(1)]
    for c in cs:
        p = Decimal(c) / 100
        q = 1 - p
        nuevo = [Decimal(0)] * (len(dp) + 1)
        for j, v in enumerate(dp):
            nuevo[j] += v * q
            nuevo[j + 1] += v * p
        dp = nuevo
    n = len(cs)
    return f"{sum(dp[n // 2 + 1:]):.25f}\n"


def aleatorio(r):
    """Input al azar para el stress test (N chico: la fuerza bruta enumera 2^N resultados)."""
    n = r.choice([1, 3, 5, 7, 9, 11])
    modo = r.random()
    if modo < 0.2:
        return entrada([r.choice([1, 99]) for _ in range(n)])
    return entrada([r.randint(1, 99) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "3\n0.30 0.60 0.80\n", "0.612\n"),
         ("ex2", "ejemplo 2 del enunciado", "1\n0.50\n", "0.5\n"),
         ("ex3", "ejemplo 3 del enunciado", "5\n0.42 0.01 0.42 0.99 0.42\n", "0.3821815872\n")]

    def add(nombre, desc, cs, esp=None):
        c.append((nombre, desc, entrada(cs), esp if esp is not None else con_decimal(cs)))

    add("b1", "N = 1, p = 0.01", [1])
    add("b2", "N = 1, p = 0.99", [99])
    add("b3", "todas 0.01: probabilidad diminuta (no imprimir en notación científica)", [1] * 11)
    add("b4", "todas 0.99: casi 1", [99] * 11)
    for k in range(1, 4):
        add(f"r{k}", "chico al azar", [r.randint(1, 99) for _ in range(r.choice([7, 9, 11]))])
    add("g1", "N = 2999, todas 0.50: exactamente 0.5 por simetría", [50] * MAXN, "0.5\n")
    add("g2", "N = 2999, todas 0.49 (suma binomial exacta)", [49] * MAXN, todas_iguales(MAXN, 49))
    add("g3", "N = 1001 al azar (comparado con DP en decimal de 50 dígitos)",
        [r.randint(1, 99) for _ in range(1001)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
