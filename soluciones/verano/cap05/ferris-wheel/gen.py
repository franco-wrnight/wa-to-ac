"""CSES 1090 — Ferris Wheel: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap05/ferris-wheel soluciones/verano/cap05/ferris-wheel/brute.py \
        soluciones/verano/cap05/ferris-wheel/gen.py
"""
import random
import sys

TITULO = "Ferris Wheel"
URL = "https://cses.fi/problemset/task/1090"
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
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    v = _enteros(lineas[0])
    assert len(v) == 2, "la primera línea debe tener n y x"
    n, x = v
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert 1 <= x <= MAXX, f"x = {x} fuera de [1, 10^9]"
    p = _enteros(lineas[1])
    assert len(p) == n, f"se esperaban {n} pesos y hay {len(p)}"
    assert all(1 <= w <= x for w in p), "hay un peso fuera de [1, x]"


def entrada(x, p):
    return f"{len(p)} {x}\n{' '.join(map(str, p))}\n"


def respuesta(x, p):
    """Codicioso desde el liviano (al revés que ref): al más liviano que queda se le busca el
    más pesado que quepa con él (con dos punteros); los pesados que no caben con nadie van solos."""
    p = sorted(p)
    i, j, gond = 0, len(p) - 1, 0
    while i <= j:
        while j > i and p[i] + p[j] > x:  # p[j] no cabe ni con el más liviano: va solo
            j -= 1
            gond += 1
        if i == j:
            gond += 1
            break
        gond += 1  # p[i] con p[j]
        i += 1
        j -= 1
    return f"{gond}\n"


def aleatorio(r):
    """Input al azar para el stress test (la bruta es O(2^n · n))."""
    x = r.randint(1, r.choice([5, 20, 100]))
    return entrada(x, [r.randint(1, x) for _ in range(r.randint(1, 10))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 10\n7 2 3 9\n", "3\n")]

    def add(nombre, desc, x, p, resp=None):
        c.append((nombre, desc, entrada(x, p), resp or respuesta(x, p)))

    add("b1", "n = 1", 5, [5])
    add("b2", "n = 2 y caben justo (suma = x)", 10, [4, 6])
    add("b3", "n = 2 y no caben juntos", 10, [5, 6])
    add("b4", "x = 1: todos pesan 1 y van solos", 1, [1, 1, 1], "3\n")
    add("b5", "a lo más 2 por góndola aunque quepan 3 por peso", 10, [1, 1, 1, 1, 1], "3\n")
    add("b6", "x = 10^9 con pesos cerca de 10^9 (sumar dos de ellos pasa de 2^31 - 1)",
        MAXX, [MAXX - 1, 1, MAXX, MAXX // 2, MAXX // 2])
    add("b7", "emparejar el pesado con el más liviano, no con el más pesado que quepa",
        10, [1, 9, 2, 8, 5])
    for k in range(1, 4):
        x = r.randint(5, 40)
        add(f"r{k}", "chico al azar", x, [r.randint(1, x) for _ in range(r.randint(5, 20))])
    add("g1", "n = 2·10^5 al azar con x = 10^9", MAXX, [r.randint(1, MAXX) for _ in range(MAXN)])
    add("g2", "n = 2·10^5, todos pesan x: n góndolas", 7, [7] * MAXN, f"{MAXN}\n")
    add("g3", "n = 2·10^5, todos <= x/2: n/2 góndolas", 1000,
        [r.randint(1, 500) for _ in range(MAXN)], f"{MAXN // 2}\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
