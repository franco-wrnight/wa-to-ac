"""CSES 1140 — Projects: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap12/projects soluciones/verano/cap12/projects/brute.py \
        soluciones/verano/cap12/projects/gen.py
"""
import bisect
import random
import sys

TITULO = "Projects"
URL = "https://cses.fi/problemset/task/1140"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXV = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert len(lineas) == n + 2, f"se esperaban {n} proyectos y hay {len(lineas) - 2}"
    for i in range(1, n + 1):
        t = _enteros(lineas[i])
        assert len(t) == 3, f"línea {i + 1}: se esperaban 3 números"
        a, b, p = t
        assert 1 <= a <= b <= MAXV, f"línea {i + 1}: no se cumple 1 ≤ a ≤ b ≤ 10^9"
        assert 1 <= p <= MAXV, f"línea {i + 1}: p fuera de [1, 10^9]"


def entrada(ps):
    return f"{len(ps)}\n" + "".join(f"{a} {b} {p}\n" for a, b, p in ps)


def respuesta(ps):
    """Otra DP (enteros de Python): por inicio, de derecha a izquierda.
    mejor[i] = máx(saltarse el i, tomarlo + mejor[primer proyecto que empieza después de b_i])."""
    ps = sorted(ps)
    inicios = [a for a, _, _ in ps]
    n = len(ps)
    mejor = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        a, b, p = ps[i]
        k = bisect.bisect_right(inicios, b)
        mejor[i] = max(mejor[i + 1], p + mejor[k])
    return f"{mejor[0]}\n"


def _al_azar(r, n, tope_dia, tope_largo, tope_p):
    ps = []
    for _ in range(n):
        a = r.randint(1, tope_dia)
        b = min(tope_dia, a + r.randint(0, tope_largo))
        ps.append((a, b, r.randint(1, tope_p)))
    return ps


def aleatorio(r):
    """Input al azar para el stress test (n chico: la fuerza bruta enumera subconjuntos)."""
    n = r.randint(1, 9)
    dias = r.choice([5, 15, 40])
    return entrada(_al_azar(r, n, dias, r.choice([0, 3, dias]), r.choice([5, 100])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4\n2 4 4\n3 6 6\n6 8 2\n5 7 3\n", "7\n")]

    def add(nombre, desc, ps):
        c.append((nombre, desc, entrada(ps), respuesta(ps)))

    add("b1", "n = 1, proyecto de un día", [(1, 1, 5)])
    add("b2", "uno termina el día que el otro empieza: se cruzan, no se pueden tomar ambos",
        [(1, 5, 10), (5, 9, 10)])
    add("b3", "uno termina el día anterior al que empieza el otro: se pueden tomar ambos",
        [(1, 4, 10), (5, 9, 10)])
    add("b4", "uno largo y caro contra varios cortos baratos que suman más",
        [(1, 10, 10), (1, 3, 4), (4, 6, 4), (7, 10, 4)])
    add("b5", "tres proyectos de 10^9 disjuntos: la suma no cabe en int",
        [(1, 1, MAXV), (2, 2, MAXV), (MAXV, MAXV, MAXV)])
    add("b6", "proyectos idénticos (mismo intervalo): solo uno",
        [(3, 7, 5), (3, 7, 8), (3, 7, 6)])
    add("b7", "días en los extremos 1 y 10^9", [(1, MAXV, 3), (1, 1, 1), (MAXV, MAXV, 1)])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", _al_azar(r, r.randint(3, 12), 30, 8, 50))
    add("g1", "n = 2·10^5 al azar con días hasta 10^5 y ganancias chicas",
        _al_azar(r, MAXN, 10**5, 50, 9))
    add("g2", "n = 2·10^4 al azar con todo hasta 10^9 (respuesta ~10^12)",
        _al_azar(r, 2 * 10**4, MAXV, 10**5, MAXV))
    add("g3", "n = 10^4 disjuntos de ganancia 10^9: respuesta 10^13",
        [(2 * i + 1, 2 * i + 1, MAXV) for i in range(10**4)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
