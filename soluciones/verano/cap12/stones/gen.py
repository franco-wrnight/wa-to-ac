"""AtCoder EDPC K — Stones: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap12/stones soluciones/verano/cap12/stones/brute.py \
        soluciones/verano/cap12/stones/gen.py
"""
import random
import sys

TITULO = "Stones"
URL = "https://atcoder.jp/contests/dp/tasks/dp_k"
TL = 2.0  # segundos
ML = 1024  # MB

MAXN = 100
MAXK = 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    t = _enteros(lineas[0])
    assert len(t) == 2, "la primera línea debe tener N y K"
    n, k = t
    assert 1 <= n <= MAXN, f"N = {n} fuera de [1, 100]"
    assert 1 <= k <= MAXK, f"K = {k} fuera de [1, 10^5]"
    a = _enteros(lineas[1])
    assert len(a) == n, f"se esperaban {n} números y hay {len(a)}"
    assert 1 <= a[0] and a[-1] <= k, "los a_i deben estar en [1, K]"
    assert all(x < y for x, y in zip(a, a[1:])), "los a_i deben ser estrictamente crecientes"


def entrada(k, a):
    return f"{len(a)} {k}\n{' '.join(map(str, a))}\n"


def aleatorio(r):
    """Input al azar para el stress test (K chico para la fuerza bruta)."""
    k = r.randint(1, r.choice([10, 60, 500]))
    n = r.randint(1, min(k, 6))
    return entrada(k, sorted(r.sample(range(1, k + 1), n)))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "2 4\n2 3\n", "First\n"),
         ("ex2", "ejemplo 2 del enunciado", "2 5\n2 3\n", "Second\n"),
         ("ex3", "ejemplo 3 del enunciado", "2 7\n2 3\n", "First\n"),
         ("ex4", "ejemplo 4 del enunciado", "3 20\n1 2 3\n", "Second\n"),
         ("ex5", "ejemplo 5 del enunciado", "3 21\n1 2 3\n", "First\n"),
         ("ex6", "ejemplo 6 del enunciado", "1 100000\n1\n", "Second\n")]

    def add(nombre, desc, k, a, esp):
        c.append((nombre, desc, entrada(k, a), esp))

    add("b1", "K = 1, a = {1}: el primero saca la única piedra", 1, [1], "First\n")
    add("b2", "a_N = K: el primero gana de una", 50, [7, 50], "First\n")
    add("b3", "a = {2}, K = 3: queda 1 piedra y nadie puede jugar más", 3, [2], "First\n")
    add("b4", "a = {2}, K = 5: 5 → 3 → 1 y al primero no le queda jugada", 5, [2], "Second\n")
    add("b5", "a = {2}, K = 4: 4 → 2 → 0, gana el segundo", 4, [2], "Second\n")
    for k in range(1, 4):
        kk = r.randint(20, 400)
        c.append((f"r{k}", "chico al azar", entrada(kk, sorted(r.sample(range(1, kk + 1), r.randint(1, 8)))),
                  None))
    # con a = {1..d}: pierde quien juega con un múltiplo de d+1 piedras
    add("g1", "N = 100, a = 1..100, K = 10^5 (no múltiplo de 101)", MAXK, list(range(1, 101)), "First\n")
    add("g2", "N = 100, a = 1..100, K = 99990 = 101·990", 99990, list(range(1, 101)), "Second\n")
    # con a = {1, 3, 5, ..., 199}: todas impares, pierde quien juega con una cantidad par
    add("g3", "N = 100 impares 1..199, K = 10^5 par", MAXK, list(range(1, 200, 2)), "Second\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
