"""CSES 2166 — Prefix Sum Queries: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap10/prefix-sum-queries soluciones/verano/cap10/prefix-sum-queries/brute.py \
        soluciones/verano/cap10/prefix-sum-queries/gen.py
"""
import random
import sys
from itertools import accumulate

TITULO = "Prefix Sum Queries"
URL = "https://cses.fi/problemset/task/2166"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXX = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.lstrip("-").isdigit() and str(int(x)) == x for x in xs), \
        f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    n, q = _enteros(lineas[0])
    assert 1 <= n <= MAXN and 1 <= q <= MAXN, "n o q fuera de [1, 2·10^5]"
    assert len(lineas) == q + 3, f"se esperaban {q} consultas"
    xs = _enteros(lineas[1])
    assert len(xs) == n, f"se esperaban {n} valores y hay {len(xs)}"
    assert all(-MAXX <= x <= MAXX for x in xs), "x_i fuera de [-10^9, 10^9]"
    for ln in lineas[2:-1]:
        t, a, b = _enteros(ln)
        if t == 1:
            assert 1 <= a <= n, f"k fuera de [1, n]: {ln!r}"
            assert -MAXX <= b <= MAXX, f"u fuera de [-10^9, 10^9]: {ln!r}"
        else:
            assert t == 2, f"tipo de consulta inválido: {ln!r}"
            assert 1 <= a <= b <= n, f"rango inválido: {ln!r}"


def entrada(xs, qs):
    return f"{len(xs)} {len(qs)}\n{' '.join(map(str, xs))}\n" + "".join(
        " ".join(map(str, c)) + "\n" for c in qs)


def respuesta(xs, qs, B=256):
    """Otra idea que la referencia, con enteros de Python: bloques de B con (suma, mejor
    prefijo) recalculados con accumulate al cambiar un valor; las puntas se recorren a mano."""
    x = xs[:]
    n = len(x)
    nb = (n + B - 1) // B

    def resumen(b):
        ps = list(accumulate(x[b * B:b * B + B]))
        return ps[-1], max(0, max(ps))

    blk = [resumen(b) for b in range(nb)]
    out = []
    for t, a, b in qs:
        if t == 1:
            x[a - 1] = b
            blk[(a - 1) // B] = resumen((a - 1) // B)
            continue
        i, s, mejor = a - 1, 0, 0
        while i < b:
            if i % B == 0 and i + B <= b:
                su, pr = blk[i // B]
                mejor = max(mejor, s + pr)
                s += su
                i += B
            else:
                s += x[i]
                mejor = max(mejor, s)
                i += 1
        out.append(mejor)
    return "".join(f"{v}\n" for v in out)


def consultas(r, n, q, top, p1=0.4):
    qs = []
    for _ in range(q):
        if r.random() < p1:
            qs.append((1, r.randint(1, n), r.randint(-top, top)))
        else:
            a = r.randint(1, n)
            qs.append((2, a, r.randint(a, n)))
    return qs


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 10, 30]))
    top = r.choice([3, 10, MAXX])
    return entrada([r.randint(-top, top) for _ in range(n)], consultas(r, n, r.randint(1, 20), top))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "8 4\n1 2 -1 3 1 -5 1 4\n2 2 6\n1 4 -2\n2 2 6\n2 3 4\n",
          "5\n2\n0\n")]

    def add(nombre, desc, xs, qs, conocida=None):
        c.append((nombre, desc, entrada(xs, qs), conocida or respuesta(xs, qs)))

    add("b1", "n = 1 negativo: el prefijo vacío da 0", [-5], [(2, 1, 1), (1, 1, 7), (2, 1, 1)])
    add("b2", "todos negativos: siempre 0", [-1, -MAXX, -3, -MAXX], [(2, 1, 4), (2, 2, 3), (2, 4, 4)])
    add("b3", "el mejor prefijo es todo el rango", [1, 2, 3, 4], [(2, 1, 4), (2, 2, 4)])
    add("b4", "un negativo grande al inicio tapa un positivo enorme después", [-MAXX, -MAXX, MAXX, MAXX, MAXX],
        [(2, 1, 5), (2, 2, 5), (2, 3, 5), (1, 1, MAXX), (2, 1, 5)])
    add("b5", "suma de 3·10^9: no cabe en int", [MAXX] * 3, [(2, 1, 3), (1, 2, -MAXX), (2, 1, 3)])
    for k in range(1, 5):
        n = r.randint(5, 40)
        add(f"r{k}", "chico al azar", [r.randint(-20, 20) for _ in range(n)], consultas(r, n, 30, 20))
    n = 10**5
    xs = [MAXX] * n
    qs = [(2, 1, n)] * 2 + consultas(r, n, 4 * 10**4, MAXX, 0.5) + [(2, 1, n)]
    add("g1", "n = 10^5 todos 10^9 (respuesta 10^14) y 4·10^4 consultas al azar", xs, qs)
    n = 5 * 10**4
    add("g2", "n = 5·10^4 con valores chicos y 10^5 consultas al azar",
        [r.randint(-9, 9) for _ in range(n)], consultas(r, n, 10**5, 9))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
