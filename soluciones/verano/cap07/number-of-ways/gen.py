"""Codeforces 466C — Number of Ways: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap07/number-of-ways soluciones/verano/cap07/number-of-ways/brute.py \
        soluciones/verano/cap07/number-of-ways/gen.py
"""
import random
import re
import sys

TITULO = "Number of Ways"
URL = "https://codeforces.com/problemset/problem/466/C"
TL = 2.0  # segundos
ML = 256  # MB

MAXN = 5 * 10**5
MAXA = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(re.fullmatch(r"0|-?[1-9][0-9]*", x) for x in xs), \
        f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 5·10^5]"
    a = _enteros(lineas[1])
    assert len(a) == n, f"se esperaban {n} números y hay {len(a)}"
    assert all(-MAXA <= x <= MAXA for x in a), "hay un a_i con |a_i| > 10^9"


def entrada(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


def respuesta(a):
    """Conteo O(n) con enteros de Python."""
    n, tot = len(a), sum(a)
    if tot % 3:
        return "0\n"
    s = tot // 3
    p = [0]
    for x in a:
        p.append(p[-1] + x)
    ans = prim = 0
    for j in range(2, n):
        prim += p[j - 1] == s
        ans += prim if p[j] == 2 * s else 0
    return f"{ans}\n"


def aleatorio(r):
    """Input al azar para el stress test (valores chicos con ceros y negativos: muchos empates)."""
    n = r.randint(1, 12)
    tope = r.choice([1, 2, 5, MAXA])
    a = [r.randint(-tope, tope) for _ in range(n)]
    if n >= 3 and r.random() < 0.5:  # ajusta el último para que la suma sea múltiplo de 3
        a[-1] -= sum(a) % 3
        if abs(a[-1]) > MAXA:
            a[-1] += 3
    return entrada(a)


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "5\n1 2 3 0 3\n", "2\n"),
         ("ex2", "ejemplo 2 del enunciado", "4\n0 1 -1 0\n", "1\n"),
         ("ex3", "ejemplo 3 del enunciado", "2\n4 1\n", "0\n")]

    def add(nombre, desc, a, esp=None):
        c.append((nombre, desc, entrada(a), esp if esp is not None else respuesta(a)))

    add("b1", "n = 1: no se puede cortar en tres", [0], "0\n")
    add("b2", "n = 2 con ceros: tampoco", [0, 0], "0\n")
    add("b3", "n = 3 con ceros: una sola forma", [0, 0, 0], "1\n")
    add("b4", "suma total no divisible por 3", [1, 1, 1, 1], "0\n")
    add("b5", "suma total negativa: -6 = 3·(-2)", [-2, -2, -2], "1\n")
    add("b6", "s = 0 con muchos ceros: los dos cortes no pueden coincidir", [0, 0, 0, 0, 0], "6\n")
    add("b7", "suma de prefijos que no cabe en int", [MAXA] * 6, "1\n")
    for i in range(1, 5):
        a = [r.randint(-3, 3) for _ in range(r.randint(3, 15))]
        a[-1] -= sum(a) % 3
        add(f"r{i}", "chico al azar con suma múltiplo de 3", a)
    N = MAXN
    add("g1", "n = 5·10^5 puros ceros: respuesta C(n-1, 2) ~ 1.25·10^11 (no cabe en int)",
        [0] * N, f"{(N - 1) * (N - 2) // 2}\n")
    a = [r.choice([-1, 0, 1]) for _ in range(N)]
    a[-1] -= sum(a) % 3
    add("g2", "n = 5·10^5 con valores en {-1, 0, 1}: muchos prefijos empatan", a)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
