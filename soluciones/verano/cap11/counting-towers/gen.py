"""CSES 2413 — Counting Towers: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap11/counting-towers soluciones/verano/cap11/counting-towers/brute.py \
        soluciones/verano/cap11/counting-towers/gen.py
"""
import random
import sys

TITULO = "Counting Towers"
URL = "https://cses.fi/problemset/task/2413"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6
MOD = 10**9 + 7


def _entero(linea):
    assert linea.isdigit() and str(int(linea)) == linea, f"línea mal escrita: {linea[:40]!r}"
    return int(linea)


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    t = _entero(lineas[0])
    assert 1 <= t <= 100, f"t = {t} fuera de [1, 100]"
    assert len(lineas) == t + 2, f"se esperaban {t} tests"
    assert all(1 <= _entero(ln) <= MAXN for ln in lineas[1:-1]), "n fuera de [1, 10^6]"


def entrada(ns):
    return f"{len(ns)}\n" + "".join(f"{n}\n" for n in ns)


_tabla = None


def respuesta(ns):
    """Misma recurrencia que la referencia, con enteros de Python (la validan la fuerza bruta
    en n chicos y el ejemplo n = 1337 del enunciado)."""
    global _tabla
    if _tabla is None:
        _tabla = [0, 2]
        a = b = 1
        for _ in range(2, MAXN + 1):
            a, b = (2 * a + b) % MOD, (a + 4 * b) % MOD
            _tabla.append((a + b) % MOD)
    return "".join(f"{_tabla[n]}\n" for n in ns)


def aleatorio(r):
    """Input al azar para el stress test (n chico: la fuerza bruta enumera las torres)."""
    return entrada([r.randint(1, 6) for _ in range(r.randint(1, 3))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3\n2\n6\n1337\n", "8\n2864\n640403945\n")]

    def add(nombre, desc, ns):
        c.append((nombre, desc, entrada(ns), respuesta(ns)))

    add("b1", "n = 1: 2 torres", [1])
    add("b2", "n = 1..8 (los que la fuerza bruta puede contar)", list(range(1, 9)))
    add("b3", "n = 10^6 (el máximo), solo", [MAXN])
    add("b4", "n repetidos", [5, 5, 1, 5])
    for k in range(1, 4):
        add(f"r{k}", "t chico, n al azar", [r.randint(1, 10**4) for _ in range(r.randint(1, 10))])
    add("g1", "t = 100, n grandes al azar", [r.randint(9 * 10**5, MAXN) for _ in range(100)])
    add("g2", "t = 100, todos n = 10^6", [MAXN] * 100)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
