"""CSES 1147 — Maximum Building I: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap08/maximum-building-i \
        soluciones/verano/cap08/maximum-building-i/brute.py \
        soluciones/verano/cap08/maximum-building-i/gen.py
"""
import random
import sys

TITULO = "Maximum Building I"
URL = "https://cses.fi/problemset/task/1147"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 1000


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) >= 3 and lineas[-1] == "", "el input debe terminar en \\n"
    n, m = _enteros(lineas[0])
    assert 1 <= n <= MAXN and 1 <= m <= MAXN, f"n = {n} o m = {m} fuera de [1, 1000]"
    assert len(lineas) == n + 2, f"se esperaban {n} filas"
    for fila in lineas[1:n + 1]:
        assert len(fila) == m, f"una fila tiene {len(fila)} caracteres, no {m}"
        assert set(fila) <= {".", "*"}, f"fila con caracteres raros: {fila[:40]!r}"
    # el enunciado no lo dice explícito; por las dudas, nunca generamos un bosque lleno
    assert any("." in fila for fila in lineas[1:n + 1]), "no hay ninguna celda libre"


def entrada(g):
    return f"{len(g)} {len(g[0])}\n" + "".join(f"{fila}\n" for fila in g)


def respuesta(g):
    """Histograma por filas + pila, en Python (sin overflow)."""
    m = len(g[0])
    h = [0] * m
    mejor = 0
    for fila in g:
        h = [h[j] + 1 if fila[j] == "." else 0 for j in range(m)]
        st = []  # índices con alturas crecientes
        for j in range(m + 1):
            cur = h[j] if j < m else 0
            while st and h[st[-1]] >= cur:
                alto = h[st.pop()]
                ancho = j - (st[-1] + 1 if st else 0)
                mejor = max(mejor, alto * ancho)
            st.append(j)
    return f"{mejor}\n"


def grilla(r, n, m, p):
    g = ["".join("*" if r.random() < p else "." for _ in range(m)) for _ in range(n)]
    if not any("." in f for f in g):
        i, j = r.randrange(n), r.randrange(m)
        g[i] = g[i][:j] + "." + g[i][j + 1:]
    return g


def aleatorio(r):
    """Input al azar para el stress test (grilla chica)."""
    return entrada(grilla(r, r.randint(1, 6), r.randint(1, 6), r.choice([0.0, 0.1, 0.3, 0.6])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 7\n...*.*.\n.*.....\n.......\n......*\n", "12\n")]

    def add(nombre, desc, g, esp=None):
        c.append((nombre, desc, entrada(g), esp if esp is not None else respuesta(g)))

    add("b1", "1×1 libre", ["."], "1\n")
    add("b2", "una sola fila", [".*...*.."], "3\n")
    add("b3", "una sola columna", [".", ".", "*", ".", ".", "."], "3\n")
    add("b4", "una sola celda libre entre árboles", ["***", "*.*", "***"], "1\n")
    add("b5", "alturas iguales seguidas (pila con >= vs >)", ["....", "....", "*..*"], "8\n")
    add("b6", "tablero de ajedrez: el mejor es 1×1", [".*.*", "*.*.", ".*.*"], "1\n")
    add("b7", "el mejor es alto y angosto, no ancho y bajo", ["*.*..", "*.*..", "*.*..", "*.*..",
                                                            "*.***", "....."], "8\n")
    for i in range(1, 5):
        add(f"r{i}", "chico al azar", grilla(r, r.randint(2, 8), r.randint(2, 8), 0.25))
    add("g1", "1000×1000 todo libre: respuesta 10^6", ["." * MAXN] * MAXN, f"{MAXN * MAXN}\n")
    add("g2", "1000×1000 con 1% de árboles al azar", grilla(r, MAXN, MAXN, 0.01))
    g = ["".join("*" if (i + j) % 2 else "." for j in range(MAXN)) for i in range(MAXN)]
    add("g3", "1000×1000 tablero de ajedrez", g, "1\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
