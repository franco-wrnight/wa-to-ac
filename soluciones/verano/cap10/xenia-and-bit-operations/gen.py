"""Codeforces 339D — Xenia and Bit Operations: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap10/xenia-and-bit-operations \
        soluciones/verano/cap10/xenia-and-bit-operations/brute.py \
        soluciones/verano/cap10/xenia-and-bit-operations/gen.py
"""
import random
import sys

TITULO = "Xenia and Bit Operations"
URL = "https://codeforces.com/problemset/problem/339/D"
TL = 2.0  # segundos
ML = 256  # MB

MAXV = 1 << 30


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    n, m = _enteros(lineas[0])
    assert 1 <= n <= 17, f"n = {n} fuera de [1, 17]"
    assert 1 <= m <= 10**5, f"m = {m} fuera de [1, 10^5]"
    assert len(lineas) == m + 3, f"se esperaban {m} consultas"
    a = _enteros(lineas[1])
    assert len(a) == 1 << n, f"se esperaban 2^n = {1 << n} valores y hay {len(a)}"
    assert all(0 <= x < MAXV for x in a), "a_i fuera de [0, 2^30)"
    for ln in lineas[2:-1]:
        p, b = _enteros(ln)
        assert 1 <= p <= 1 << n, f"p fuera de [1, 2^n]: {ln!r}"
        assert 0 <= b < MAXV, f"b fuera de [0, 2^30): {ln!r}"


def entrada(n, a, qs):
    return f"{n} {len(qs)}\n{' '.join(map(str, a))}\n" + "".join(f"{p} {b}\n" for p, b in qs)


def respuesta_numpy(a, qs):
    """Recalcula todo el arreglo en cada consulta, vectorizado (solo para m chico)."""
    import numpy as np
    x = np.array(a, dtype=np.int64)
    out = []
    for p, b in qs:
        x[p - 1] = b
        v, usar_or = x, True
        while len(v) > 1:
            v = (v[0::2] | v[1::2]) if usar_or else (v[0::2] ^ v[1::2])
            usar_or = not usar_or
        out.append(int(v[0]))
    return "".join(f"{v}\n" for v in out)


def respuesta_camino(n, a, qs):
    """Árbol completo en Python: cada cambio recalcula los n nodos de su camino a la raíz."""
    sz = 1 << n
    t = [0] * sz + a[:]
    for v in range(sz - 1, 0, -1):
        h = n - (v.bit_length() - 1)
        t[v] = (t[2 * v] | t[2 * v + 1]) if h % 2 else (t[2 * v] ^ t[2 * v + 1])
    out = []
    for p, b in qs:
        v = sz + p - 1
        t[v] = b
        v //= 2
        while v:
            h = n - (v.bit_length() - 1)
            t[v] = (t[2 * v] | t[2 * v + 1]) if h % 2 else (t[2 * v] ^ t[2 * v + 1])
            v //= 2
        out.append(t[1])
    return "".join(f"{v}\n" for v in out)


def al_azar(r, n, m, top):
    return [r.randrange(top) for _ in range(1 << n)], [(r.randint(1, 1 << n), r.randrange(top)) for _ in range(m)]


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([2, 4, 6]))
    return entrada(n, *al_azar(r, n, r.randint(1, 15), r.choice([4, 16, MAXV])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "2 4\n1 6 3 5\n1 4\n3 4\n1 2\n1 2\n", "1\n3\n3\n3\n")]

    def add(nombre, desc, n, a, qs, conocida=None):
        c.append((nombre, desc, entrada(n, a, qs), conocida or respuesta_numpy(a, qs)))

    add("b1", "n = 1: un solo OR", 1, [5, 2], [(1, 0), (2, 0), (2, MAXV - 1)])
    add("b2", "n = 3 (impar): la raíz es OR", 3, [1, 2, 4, 8, 16, 32, 64, 128], [(8, 0), (1, 255), (5, 3)])
    add("b3", "todos ceros, y después un solo bit alto", 4, [0] * 16, [(16, 1 << 29), (1, 1 << 29), (16, 0)])
    add("b4", "valores máximos 2^30 - 1", 2, [MAXV - 1] * 4, [(1, MAXV - 1), (2, 0), (3, 0), (4, 0)])
    for k in range(1, 5):
        n = r.randint(2, 6)
        add(f"r{k}", "chico al azar", n, *al_azar(r, n, 20, r.choice([8, MAXV])))
    a, qs = al_azar(r, 16, 2000, MAXV)
    add("g1", "n = 16, valores hasta 2^30, 2000 cambios (todo recalculado con numpy)", 16, a, qs)
    a, qs = al_azar(r, 17, 10**5, 1000)
    add("g2", "n = 17, m = 10^5 (el máximo): recalcular todo en cada cambio no alcanza", 17, a, qs,
        respuesta_camino(17, a, qs))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
