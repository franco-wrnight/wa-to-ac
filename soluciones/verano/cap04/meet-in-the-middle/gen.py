"""CSES 1628 — Meet in the Middle: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap04/meet-in-the-middle \
        soluciones/verano/cap04/meet-in-the-middle/brute.py \
        soluciones/verano/cap04/meet-in-the-middle/gen.py
"""
import random
import sys
from collections import Counter
from math import comb

TITULO = "Meet in the Middle"
URL = "https://cses.fi/problemset/task/1628"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 40
MAXV = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    v = _enteros(lineas[0])
    assert len(v) == 2, "la primera línea debe tener n y x"
    n, x = v
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 40]"
    assert 1 <= x <= MAXV, f"x = {x} fuera de [1, 10^9]"
    t = _enteros(lineas[1])
    assert len(t) == n, f"se esperaban {n} números y hay {len(t)}"
    assert all(1 <= v <= MAXV for v in t), "hay un t_i fuera de [1, 10^9]"


def entrada(x, t):
    return f"{len(t)} {x}\n{' '.join(map(str, t))}\n"


def contar(x, t):
    """Con un Counter de Python sobre las sumas de cada mitad (para n grande; la bruta no llega)."""
    def sumas(v):
        s = [0]
        for e in v:
            s += [a + e for a in s]
        return s
    h = len(t) // 2
    cnt = Counter(sumas(t[:h]))
    return sum(cnt[x - b] for b in sumas(t[h:]))


def aleatorio(r):
    """Input al azar para el stress test (n chico: la bruta recorre 2^n máscaras)."""
    n = r.randint(1, 12)
    tope = r.choice([3, 10, 100, MAXV])
    t = [r.randint(1, tope) for _ in range(n)]
    x = r.choice([r.randint(1, min(MAXV, max(1, sum(t)))), r.randint(1, tope)])
    return entrada(x, t)


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 5\n1 2 3 2\n", "3\n")]

    def add(nombre, desc, x, t, resp):
        c.append((nombre, desc, entrada(x, t), f"{resp}\n"))

    add("b1", "n = 1 y el único elemento es x", 7, [7], 1)
    add("b2", "n = 1 y no alcanza", 7, [3], 0)
    add("b3", "ningún subconjunto suma x", 1, [2, 4, 6, 8], 0)
    add("b4", "n = 40, todos 1, x = 20: C(40, 20) = 137846528820 (no cabe en int)",
        20, [1] * 40, comb(40, 20))
    add("b5", "n = 40, todos 10^9, x = 10^9: 40 formas (las sumas llegan a 4·10^10)",
        MAXV, [MAXV] * 40, 40)
    add("b6", "n = 40, potencias de 2 repetidas: muchas sumas iguales en cada mitad",
        2**20 - 1, [2**(i % 20) for i in range(40)], contar(2**20 - 1, [2**(i % 20) for i in range(40)]))
    add("b7", "n = 40, todos 1, x = 1: 40", 1, [1] * 40, 40)
    add("b8", "n = 39 (impar), todos 1, x = 19: C(39, 19)", 19, [1] * 39, comb(39, 19))
    for k in range(1, 4):
        t = [r.randint(1, 10) for _ in range(r.randint(5, 14))]
        x = r.randint(1, sum(t))
        add(f"r{k}", "n chico y valores chicos al azar", x, t, contar(x, t))
    t = [r.randint(1, 20) for _ in range(40)]
    add("g1", "n = 40 con valores en [1, 20], x a la mitad de la suma total", sum(t) // 2, t,
        contar(sum(t) // 2, t))
    t = [r.randint(1, MAXV // 20) for _ in range(40)]
    x = sum(r.sample(t, 20))
    add("g2", "n = 40 con valores grandes; x es la suma de 20 de ellos", min(x, MAXV), t,
        contar(min(x, MAXV), t))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
