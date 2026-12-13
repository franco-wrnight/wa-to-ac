"""CSES 1070 — Permutations: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap02/permutations soluciones/verano/cap02/permutations/brute.py \
        soluciones/verano/cap02/permutations/gen.py
Hay varias respuestas válidas: ./cses test usa checker.py.
"""
import random
import sys

TITULO = "Permutations"
URL = "https://cses.fi/problemset/task/1070"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    n = int(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^6]"


def respuesta(n):
    """Una respuesta válida cualquiera (el checker acepta otras)."""
    if n in (2, 3):
        return "NO SOLUTION\n"
    return " ".join(map(str, list(range(2, n + 1, 2)) + list(range(1, n + 1, 2)))) + "\n"


def aleatorio(r):
    """Input al azar para el stress test (la fuerza bruta prueba las n! permutaciones)."""
    return f"{r.randint(1, 8)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [
        ("ex1", "ejemplo 1 del enunciado", "5\n", "4 2 5 3 1\n"),
        ("ex2", "ejemplo 2 del enunciado", "3\n", "NO SOLUTION\n"),
    ]
    fijos = [
        (1, "n = 1: la permutación \"1\" sí sirve (no hay vecinos)"),
        (2, "n = 2: NO SOLUTION"),
        (4, "n = 4: el menor n > 1 con solución (2 4 1 3); pares-luego-impares en otro orden falla"),
        (6, "n = 6"),
        (7, "n = 7: impar"),
    ]
    for k, (n, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, f"{n}\n", respuesta(n)))
    for k in range(1, 4):
        n = r.randint(8, 200)
        c.append((f"r{k}", "n al azar", f"{n}\n", respuesta(n)))
    # n = 10^6 daría una salida de ~7 MB: se queda en 3·10^5 para no inflar el repo.
    c.append(("g1", "n = 99999: grande e impar", "99999\n", respuesta(99999)))
    c.append(("g2", "n = 3·10^5: grande y par (salida de ~2 MB)", "300000\n", respuesta(300000)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
