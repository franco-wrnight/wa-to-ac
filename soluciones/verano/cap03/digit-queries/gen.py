"""CSES 2431 — Digit Queries: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap03/digit-queries soluciones/verano/cap03/digit-queries/brute.py \
        soluciones/verano/cap03/digit-queries/gen.py
"""
import random
import sys

TITULO = "Digit Queries"
URL = "https://cses.fi/problemset/task/2431"
TL = 1.0  # segundos
ML = 512  # MB

MAXQ = 1000
MAXK = 10**18


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "debe terminar en \\n"
    (q,) = _enteros(lineas[0])
    assert 1 <= q <= MAXQ, f"q = {q} fuera de [1, 1000]"
    assert len(lineas) == q + 2, f"se esperaban {q} consultas y hay {len(lineas) - 2}"
    for ln in lineas[1:-1]:
        (k,) = _enteros(ln)
        assert 1 <= k <= MAXK, f"k = {k} fuera de [1, 10^18]"


def largo_hasta(m):
    """Cantidad de dígitos de 123...m (con enteros de Python)."""
    tot, d, ini = 0, 1, 1
    while ini <= m:
        fin = min(m, ini * 10 - 1)
        tot += (fin - ini + 1) * d
        d += 1
        ini *= 10
    return tot


def digito(k):
    """Otra idea que la de ref: búsqueda binaria del primer m con largo_hasta(m) >= k."""
    lo, hi = 1, 10**18
    while lo < hi:
        mid = (lo + hi) // 2
        if largo_hasta(mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    s = str(lo)
    return s[k - largo_hasta(lo - 1) - 1]


def entrada(ks):
    return f"{len(ks)}\n" + "".join(f"{k}\n" for k in ks)


def respuesta(ks):
    return "".join(f"{digito(k)}\n" for k in ks)


def aleatorio(r):
    """Input al azar para el stress test (k chico: la bruta escribe la cadena)."""
    tope = r.choice([20, 200, 5000, 200000])
    return entrada([r.randint(1, tope) for _ in range(r.randint(1, 10))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3\n7\n19\n12\n", "7\n4\n1\n")]

    def add(nombre, desc, ks):
        c.append((nombre, desc, entrada(ks), respuesta(ks)))

    add("b1", "k = 1", [1])
    add("b2", "los primeros 30 dígitos uno por uno", list(range(1, 31)))
    add("b3", "cambios de bloque: 9|10, 189|190 (100 empieza), 2889|2890 (1000 empieza)",
        [9, 10, 11, 189, 190, 191, 192, 2889, 2890, 2891, 38889, 38890])
    # inicio del bloque de d dígitos: posición 1 + sum_{i<d} 9·10^(i-1)·i
    inicios, pos = [], 1
    for d in range(1, 19):
        inicios.append(pos)
        pos += 9 * 10 ** (d - 1) * d
    bordes = sorted({p + o for p in inicios for o in (-1, 0, 1) if 1 <= p + o <= MAXK})
    add("b4", "alrededor del inicio de cada bloque de d dígitos, d = 1..18", bordes)
    add("b5", "k = 10^18 y vecinos (el bloque de 17 dígitos; d·cnt ya no cabe en int)",
        [MAXK, MAXK - 1, MAXK - 2, 10**17, 10**12, 2**31, 2**32, 2**31 - 1])
    for k in range(1, 3):
        add(f"r{k}", "k chicos al azar", [r.randint(1, 3000) for _ in range(20)])
    add("r3", "k de magnitudes variadas", [r.randint(1, 10 ** r.randint(1, 18)) for _ in range(50)])
    add("g1", "q = 1000 consultas grandes al azar", [r.randint(1, MAXK) for _ in range(MAXQ)])
    add("g2", "q = 1000 consultas cerca de 10^18", [MAXK - r.randint(0, 10**6) for _ in range(MAXQ)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
