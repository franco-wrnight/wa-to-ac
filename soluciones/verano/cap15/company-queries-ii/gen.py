"""CSES 1688 — Company Queries II: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap15/company-queries-ii soluciones/verano/cap15/company-queries-ii/brute.py \
        soluciones/verano/cap15/company-queries-ii/gen.py
"""
import random
import sys

TITULO = "Company Queries II"
URL = "https://cses.fi/problemset/task/1688"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXQ = 2 * 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    lineas = lineas[:-1]
    n, q = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert 1 <= q <= MAXQ, f"q = {q} fuera de [1, 2·10^5]"
    assert len(lineas) == q + 2, f"se esperaban la línea de jefes y {q} consultas"
    if n == 1:
        assert lineas[1] == "", "con n = 1 la línea de jefes va vacía"
    else:
        e = _enteros(lineas[1])
        assert len(e) == n - 1, f"se esperaban {n - 1} jefes y hay {len(e)}"
        assert all(1 <= x <= i - 1 for i, x in enumerate(e, 2)), "hay un e_i fuera de [1, i-1]"
    for ln in lineas[2:]:
        ab = _enteros(ln)
        assert len(ab) == 2 and all(1 <= x <= n for x in ab), f"consulta inválida: {ln!r}"


def entrada(jefe, qs):
    """jefe[i] para i = 2..n (jefe[0] y jefe[1] no se usan)."""
    n = len(jefe) - 1
    return f"{n} {len(qs)}\n{' '.join(map(str, jefe[2:]))}\n" + "".join(f"{a} {b}\n" for a, b in qs)


def respuesta_subiendo(jefe, qs):
    """Subir el más profundo hasta igualar profundidades y luego ambos juntos. O(profundidad)."""
    n = len(jefe) - 1
    dep = [0] * (n + 1)
    for i in range(2, n + 1):
        dep[i] = dep[jefe[i]] + 1
    out = []
    for a, b in qs:
        while dep[a] > dep[b]:
            a = jefe[a]
        while dep[b] > dep[a]:
            b = jefe[b]
        while a != b:
            a, b = jefe[a], jefe[b]
        out.append(a)
    return "\n".join(map(str, out)) + "\n"


def jefes(n, tipo, r):
    j = [0, 0]
    for i in range(2, n + 1):
        if tipo == "azar":
            j.append(r.randint(1, i - 1))
        elif tipo == "camino":
            j.append(i - 1)
        elif tipo == "estrella":
            j.append(1)
        elif tipo == "profundo":
            j.append(r.randint(max(1, i - 3), i - 1))
        elif tipo == "binario":
            j.append(i // 2)
    return j


def consultas(n, q, r):
    return [(r.randint(1, n), r.randint(1, n)) for _ in range(q)]


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 8, 30]))
    tipo = r.choice(["azar", "azar", "camino", "estrella", "profundo", "binario"])
    return entrada(jefes(n, tipo, r), consultas(n, r.randint(1, 10), r))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5 3\n1 1 3 3\n4 5\n2 5\n1 4\n", "3\n1\n1\n")]

    def add(nombre, desc, jefe, qs, esp=None):
        c.append((nombre, desc, entrada(jefe, qs), esp or respuesta_subiendo(jefe, qs)))

    add("b1", "n = 1: la línea de jefes va vacía y la respuesta es 1", [0, 0], [(1, 1), (1, 1)])
    add("b2", "a = b, y uno es ancestro del otro", jefes(8, "camino", r),
        [(5, 5), (3, 7), (7, 3), (1, 8), (8, 8)])
    add("b3", "estrella: todo par de hojas distintas da 1", jefes(7, "estrella", r),
        [(2, 3), (4, 7), (5, 5), (1, 6)])
    add("b4", "árbol binario: profundidades distintas", jefes(31, "binario", r),
        [(16, 3), (31, 30), (17, 18), (8, 31), (20, 21), (24, 27)])
    for k in range(1, 5):
        n = r.randint(5, 50)
        add(f"r{k}", "árbol chico al azar", jefes(n, r.choice(["azar", "profundo"]), r),
            consultas(n, r.randint(5, 20), r))
    j = jefes(MAXN, "azar", r)
    add("g1", "n = q = 2·10^5 al azar", j, consultas(MAXN, MAXQ, r))
    j = jefes(MAXN, "camino", r)
    qs = consultas(MAXN, MAXQ, r)
    add("g2", "n = q = 2·10^5 camino 1-2-...-n: subir de a uno es O(nq) (respuesta min(a, b))",
        j, qs, "\n".join(str(min(a, b)) for a, b in qs) + "\n")
    # dos cadenas desde 1: 2..m y m+1..n
    m = MAXN // 2
    j = [0, 0, 1] + [i - 1 for i in range(3, m + 1)] + [1] + [i - 1 for i in range(m + 2, MAXN + 1)]
    qs = consultas(MAXN, MAXQ, r)
    lado = lambda v: 0 if v == 1 else 1 if v <= m else 2
    add("g3", "n = q = 2·10^5 dos cadenas de 10^5 colgando de 1", j, qs,
        "\n".join(str(min(a, b) if lado(a) == lado(b) else 1) for a, b in qs) + "\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
