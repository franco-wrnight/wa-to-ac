"""CSES 1084 — Apartments: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap05/apartments soluciones/verano/cap05/apartments/brute.py \
        soluciones/verano/cap05/apartments/gen.py
"""
import random
import sys
from collections import Counter

TITULO = "Apartments"
URL = "https://cses.fi/problemset/task/1084"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXK = 10**9
MAXV = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 4 and lineas[3] == "", "deben ser tres líneas terminadas en \\n"
    v = _enteros(lineas[0])
    assert len(v) == 3, "la primera línea debe tener n, m y k"
    n, m, k = v
    assert 1 <= n <= MAXN and 1 <= m <= MAXN, f"n = {n} o m = {m} fuera de [1, 2·10^5]"
    assert 0 <= k <= MAXK, f"k = {k} fuera de [0, 10^9]"
    a, b = _enteros(lineas[1]), _enteros(lineas[2])
    assert len(a) == n, f"se esperaban {n} tamaños deseados y hay {len(a)}"
    assert len(b) == m, f"se esperaban {m} departamentos y hay {len(b)}"
    assert all(1 <= x <= MAXV for x in a + b), "hay un tamaño fuera de [1, 10^9]"


def entrada(k, a, b):
    return f"{len(a)} {len(b)} {k}\n{' '.join(map(str, a))}\n{' '.join(map(str, b))}\n"


def respuesta(k, a, b):
    """Codicioso recorriendo departamentos (al revés que ref): cada departamento, de menor a
    mayor, se lo lleva el postulante más chico que todavía lo acepta."""
    a, b = sorted(a), sorted(b)
    i = cnt = 0
    for x in b:
        while i < len(a) and a[i] + k < x:
            i += 1
        if i < len(a) and a[i] - k <= x:
            cnt += 1
            i += 1
    return f"{cnt}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n, m = r.randint(1, 8), r.randint(1, 8)
    tope = r.choice([5, 20, 100])
    k = r.randint(0, tope // 4)
    return entrada(k, [r.randint(1, tope) for _ in range(n)], [r.randint(1, tope) for _ in range(m)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 3 5\n60 45 80 60\n30 60 75\n", "2\n")]

    def add(nombre, desc, k, a, b, resp=None):
        c.append((nombre, desc, entrada(k, a, b), resp or respuesta(k, a, b)))

    add("b1", "n = m = 1, calza justo en el borde a + k", 3, [10], [13])
    add("b2", "n = m = 1, se pasa por uno (a - k - 1)", 3, [10], [6])
    add("b3", "k = 0: solo tamaños exactos", 0, [5, 5, 7, 9], [5, 7, 7, 8])
    add("b4", "k = 10^9 y tamaños extremos: todos aceptan todo (a + k = 2·10^9 no cabe en int)",
        MAXK, [1, MAXV, 1, MAXV], [MAXV, 1, MAXV])
    add("b5", "un departamento sirve a dos; hay que dárselo al que no tiene otra opción",
        1, [1, 2], [2, 3])
    add("b6", "más departamentos que postulantes", 2, [10], [1, 5, 9, 11, 30])
    add("b7", "nadie calza", 1, [1, 2, 3], [100, 200])
    for k in range(1, 4):
        tope = 50
        add(f"r{k}", "chico al azar", r.randint(0, 5),
            [r.randint(1, tope) for _ in range(r.randint(5, 20))],
            [r.randint(1, tope) for _ in range(r.randint(5, 20))])
    n = 5 * 10**4
    a = [r.randint(1, MAXV) for _ in range(n)]
    b = [r.randint(1, MAXV) for _ in range(n)]
    add("g1", "n = m = 5·10^4 con tamaños hasta 10^9 y k = 5000", 5000, a, b)
    a = [r.randint(1, 9999) for _ in range(MAXN)]
    b = [r.randint(1, 9999) for _ in range(MAXN)]
    exacto = sum((Counter(a) & Counter(b)).values())
    add("g2", "n = m = 2·10^5 con k = 0 (respuesta = tamaños en común, contada con Counter)",
        0, a, b, f"{exacto}\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
