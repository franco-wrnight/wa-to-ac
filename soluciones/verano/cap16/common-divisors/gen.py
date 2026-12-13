"""CSES 1081 — Common Divisors: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap16/common-divisors soluciones/verano/cap16/common-divisors/brute.py \
        soluciones/verano/cap16/common-divisors/gen.py
"""
import random
import sys
from collections import Counter

TITULO = "Common Divisors"
URL = "https://cses.fi/problemset/task/1081"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXX = 10**6


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 2 <= n <= MAXN, f"n = {n} fuera de [2, 2·10^5]"
    xs = _enteros(lineas[1])
    assert len(xs) == n, f"se esperaban {n} números y hay {len(xs)}"
    assert all(1 <= x <= MAXX for x in xs), "hay un x_i fuera de [1, 10^6]"


def entrada(xs):
    return f"{len(xs)}\n{' '.join(map(str, xs))}\n"


_SPF = None


def respuesta(xs):
    """Otra idea que la de ref: factorizar cada x con la criba del menor primo, generar sus
    divisores y quedarse con el mayor divisor que aparece en al menos dos x."""
    global _SPF
    if _SPF is None:
        _SPF = list(range(MAXX + 1))
        for p in range(2, 1001):
            if _SPF[p] == p:
                for m in range(p * p, MAXX + 1, p):
                    if _SPF[m] == m:
                        _SPF[m] = p
    cuenta = Counter()
    for x, veces in Counter(xs).items():
        divs = [1]
        while x > 1:
            p, e = _SPF[x], 0
            while x % p == 0:
                x //= p
                e += 1
            divs = [d * p**k for d in divs for k in range(e + 1)]
        for d in divs:
            cuenta[d] += veces
    return f"{max(d for d, k in cuenta.items() if k >= 2)}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(2, r.choice([3, 10, 40]))
    tope = r.choice([10, 100, 1000, MAXX])
    return entrada([r.randint(1, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n3 14 15 7 9\n", "7\n")]

    def add(nombre, desc, xs):
        c.append((nombre, desc, entrada(xs), respuesta(xs)))

    add("b1", "n = 2, los dos iguales a 10^6: un número repetido es su propio gcd", [MAXX, MAXX])
    add("b2", "n = 2, coprimos: la respuesta es 1", [999983, MAXX])
    add("b3", "todos 1", [1, 1, 1, 1])
    add("b4", "el mayor gcd no involucra al máximo del arreglo", [MAXX, 999999, 2 * 333331, 333331])
    add("b5", "uno es múltiplo del otro", [7, 500000, 250000, 3])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", [r.randint(1, 1000) for _ in range(r.randint(2, 30))])
    add("g1", "n = 2·10^5 al azar hasta 10^6", [r.randint(1, MAXX) for _ in range(MAXN)])
    # primos distintos de [5·10^5, 10^6] más un par 2p, 3p con p ~ 3·10^5: el gcd máximo es p
    criba = bytearray([1]) * (MAXX + 1)
    for i in range(2, 1001):
        if criba[i]:
            criba[i * i::i] = bytearray(len(criba[i * i::i]))
    grandes = [p for p in range(500001, MAXX + 1) if criba[p]]
    p = max(q for q in range(2, 333334) if criba[q])
    xs = r.sample(grandes, min(len(grandes), MAXN - 2)) + [2 * p, 3 * p]
    xs += [1] * (MAXN - len(xs))
    r.shuffle(xs)
    add("g2", f"n = 2·10^5: primos grandes distintos, unos y el par {2 * p}, {3 * p} "
        "(probar pares es cuadrático)", xs)
    xs = [q for q in range(2, MAXX + 1) if criba[q]] + [1] * (MAXN - 78498)
    r.shuffle(xs)
    add("g3", "n = 2·10^5: los 78 498 primos hasta 10^6 y el resto unos: la respuesta es 1 "
        "(hay que bajar hasta d = 1)", xs)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
