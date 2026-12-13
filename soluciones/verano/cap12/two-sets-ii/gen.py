"""CSES 1093 — Two Sets II: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap12/two-sets-ii soluciones/verano/cap12/two-sets-ii/brute.py \
        soluciones/verano/cap12/two-sets-ii/gen.py
"""
import random
import sys

TITULO = "Two Sets II"
URL = "https://cses.fi/problemset/task/1093"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 500
MOD = 10**9 + 7


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    x = lineas[0]
    assert x.isdigit() and str(int(x)) == x, f"línea mal escrita: {x[:40]!r}"
    assert 1 <= int(x) <= MAXN, f"n = {x} fuera de [1, 500]"


def respuesta(n):
    """Cuenta exacta con enteros de Python (sin módulo ni inverso) y recién al final % MOD."""
    total = n * (n + 1) // 2
    if total % 2:
        return "0\n"
    t = total // 2
    formas = [1] + [0] * t
    for i in range(1, n + 1):
        for j in range(t, i - 1, -1):
            formas[j] += formas[j - i]
    return f"{formas[t] // 2 % MOD}\n"


def aleatorio(r):
    """Input al azar para el stress test (n chico: la fuerza bruta enumera subconjuntos)."""
    return f"{r.randint(1, 16)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "7\n", "4\n")]

    def add(nombre, desc, n):
        c.append((nombre, desc, f"{n}\n", respuesta(n)))

    add("b1", "n = 1: suma impar, 0 formas", 1)
    add("b2", "n = 2: suma impar", 2)
    add("b3", "n = 3: {1,2} y {3}, una sola forma (no contar dos veces)", 3)
    add("b4", "n = 4: {1,4} y {2,3}", 4)
    add("b5", "n = 5: suma 15 impar", 5)
    for k, n in enumerate(sorted(r.sample(range(8, 40), 3)), 1):
        add(f"r{k}", "n chico al azar", n)
    add("b6", "n = 40: la cuenta ya pasa 10^9+7 (hay que tomar módulo)", 40)
    add("g1", "n = 500 (el máximo): suma 125250, par", 500)
    add("g2", "n = 499: suma 124750, par", 499)
    add("g3", "n = 498: suma 124251 impar, respuesta 0", 498)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
