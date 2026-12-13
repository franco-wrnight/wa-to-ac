"""CSES 1651 — Range Update Queries: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap10/range-update-queries \
        soluciones/verano/cap10/range-update-queries/brute.py \
        soluciones/verano/cap10/range-update-queries/gen.py
"""
import random
import sys

TITULO = "Range Update Queries"
URL = "https://cses.fi/problemset/task/1651"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXX = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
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
    assert all(1 <= x <= MAXX for x in xs), "x_i fuera de [1, 10^9]"
    for ln in lineas[2:-1]:
        t, *r = _enteros(ln)
        if t == 1:
            assert len(r) == 3, f"consulta mal formada: {ln!r}"
            a, b, u = r
            assert 1 <= a <= b <= n, f"rango inválido: {ln!r}"
            assert 1 <= u <= MAXX, f"u fuera de [1, 10^9]: {ln!r}"
        else:
            assert t == 2 and len(r) == 1, f"consulta mal formada: {ln!r}"
            assert 1 <= r[0] <= n, f"k fuera de [1, n]: {ln!r}"


def entrada(xs, qs):
    return f"{len(xs)} {len(qs)}\n{' '.join(map(str, xs))}\n" + "".join(
        " ".join(map(str, c)) + "\n" for c in qs)


def respuesta(xs, qs, bloque=128):
    """Otra idea que la referencia, con enteros de Python: cada `bloque` consultas se
    reconstruye el arreglo completo desde un arreglo de diferencias (accumulate), y dentro
    del bloque se suman a mano las actualizaciones del bloque que cubren a k."""
    from itertools import accumulate
    n = len(xs)
    dif = [0] * (n + 1)
    out = []
    for i0 in range(0, len(qs), bloque):
        base = list(accumulate(dif))
        pend = []
        for c in qs[i0:i0 + bloque]:
            if c[0] == 1:
                pend.append(c[1:])
            else:
                k = c[1]
                out.append(xs[k - 1] + base[k - 1] + sum(u for a, b, u in pend if a <= k <= b))
        for a, b, u in pend:
            dif[a - 1] += u
            dif[b] -= u
    return "".join(f"{v}\n" for v in out)


def consultas(r, n, q, umax, p1=0.5):
    qs = []
    for _ in range(q):
        if r.random() < p1:
            a = r.randint(1, n)
            qs.append((1, a, r.randint(a, n), r.randint(1, umax)))
        else:
            qs.append((2, r.randint(1, n)))
    return qs


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 10, 30]))
    umax = r.choice([5, MAXX])
    xs = [r.randint(1, umax) for _ in range(n)]
    return entrada(xs, consultas(r, n, r.randint(1, 20), umax))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "8 3\n3 2 4 5 1 1 5 3\n2 4\n1 2 5 1\n2 4\n", "5\n6\n")]

    def add(nombre, desc, xs, qs, conocida=None):
        c.append((nombre, desc, entrada(xs, qs), conocida or respuesta(xs, qs)))

    add("b1", "n = 1, q = 1: solo consultar", [7], [(2, 1)])
    add("b2", "n = 1: actualizar y consultar", [MAXX], [(1, 1, 1, MAXX), (2, 1), (1, 1, 1, 1), (2, 1)])
    add("b3", "rangos que tocan los bordes 1 y n", [1, 1, 1, 1, 1],
        [(1, 1, 1, 10), (1, 5, 5, 20), (1, 1, 5, 1), (2, 1), (2, 3), (2, 5), (1, 2, 4, 3), (2, 2), (2, 4)])
    add("b4", "consultas de tipo 1 solamente salvo la última", [5, 4, 3],
        [(1, 1, 2, 2), (1, 2, 3, 3), (1, 1, 3, 4), (2, 2)])
    add("b5", "3 sumas de 10^9 sobre 10^9: 4·10^9 ya no cabe en int", [MAXX] * 4,
        [(1, 1, 4, MAXX)] * 3 + [(2, 1), (2, 4)])
    for k in range(1, 5):
        n = r.randint(5, 40)
        add(f"r{k}", "chico al azar", [r.randint(1, 100) for _ in range(n)], consultas(r, n, 30, 100))
    n = MAXN
    qs = []
    for i in range(6 * 10**4):
        qs.append((1, 1, n, MAXX) if i % 2 == 0 else (2, r.randint(1, n)))
    # cada consulta de tipo 2 ve todas las actualizaciones anteriores: respuesta en O(1) a mano
    xs = [r.randint(1, 9) for _ in range(n)]
    esp = "".join(f"{xs[k - 1] + (i // 2 + 1) * MAXX}\n" for i, (t, *rest) in enumerate(qs) if t == 2
                  for k in [rest[0]])
    add("g1", "n = 2·10^5, 6·10^4 consultas: 3·10^4 sumas de 10^9 a todo (valores ~3·10^13)", xs, qs, esp)
    n = 5 * 10**4
    xs = [r.randint(1, MAXX) for _ in range(n)]
    add("g2", "n = 5·10^4 con x_i grandes, 5·10^4 consultas al azar", xs, consultas(r, n, 5 * 10**4, MAXX))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
