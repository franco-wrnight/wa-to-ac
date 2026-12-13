"""Codeforces 474B — Worms: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap06/worms soluciones/verano/cap06/worms/brute.py \
        soluciones/verano/cap06/worms/gen.py
"""
import random
import sys

TITULO = "Worms"
URL = "https://codeforces.com/problemset/problem/474/B"
TL = 1.0  # segundos
ML = 256  # MB

MAXN = 10**5
MAXA = 10**3
MAXSUM = 10**6
MAXM = 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 5 and lineas[4] == "", "deben ser cuatro líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^5]"
    a = _enteros(lineas[1])
    assert len(a) == n, f"se esperaban {n} montones y hay {len(a)}"
    assert all(1 <= x <= MAXA for x in a), "hay un a_i fuera de [1, 10^3]"
    tot = sum(a)
    assert tot <= MAXSUM, f"la suma de los a_i es {tot} > 10^6"
    (m,) = _enteros(lineas[2])
    assert 1 <= m <= MAXM, f"m = {m} fuera de [1, 10^5]"
    qs = _enteros(lineas[3])
    assert len(qs) == m, f"se esperaban {m} etiquetas y hay {len(qs)}"
    assert all(1 <= q <= tot for q in qs), "hay una etiqueta fuera de [1, suma de a_i]"


def entrada(a, qs):
    return f"{len(a)}\n{' '.join(map(str, a))}\n{len(qs)}\n{' '.join(map(str, qs))}\n"


def respuesta(a, qs):
    monton = [0]
    for i, ai in enumerate(a, 1):
        monton.extend([i] * ai)
    return "".join(f"{monton[q]}\n" for q in qs)


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, 8)
    a = [r.randint(1, r.choice([1, 3, 10])) for _ in range(n)]
    tot = sum(a)
    return entrada(a, [r.randint(1, tot) for _ in range(r.randint(1, 10))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n2 7 3 4 9\n3\n1 25 11\n", "1\n5\n3\n")]

    def add(nombre, desc, a, qs):
        c.append((nombre, desc, entrada(a, qs), respuesta(a, qs)))

    add("b1", "n = 1, a = 1, un solo gusano", [1], [1])
    add("b2", "todos los montones de 1 gusano: la respuesta es q", [1] * 6, [6, 1, 3, 4])
    add("b3", "primero y último gusano de cada montón (bordes de los prefijos)", [3, 1, 4, 2],
        [1, 3, 4, 5, 8, 9, 10])
    add("b4", "n = 1 con 10^3 gusanos", [MAXA], [1, 500, MAXA])
    for i in range(1, 5):
        a = [r.randint(1, 10) for _ in range(r.randint(1, 10))]
        add(f"r{i}", "chico al azar", a, [r.randint(1, sum(a)) for _ in range(r.randint(1, 10))])
    a = [r.randint(1, 18) for _ in range(MAXN)]  # suma ~9.5·10^5 <= 10^6
    add("g1", "n = m = 10^5 al azar", a, [r.randint(1, sum(a)) for _ in range(MAXM)])
    a = [MAXA] * 1000
    bordes = [k for i in range(1, 1001) for k in (1000 * i - 999, 1000 * i)]
    add("g2", "1000 montones de 10^3 (suma 10^6, el máximo); consultas en los bordes",
        a, (bordes * 50)[:MAXM])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
