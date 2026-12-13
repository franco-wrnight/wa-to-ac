"""CSES 2165 — Tower of Hanoi: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap04/tower-of-hanoi soluciones/verano/cap04/tower-of-hanoi/brute.py \
        soluciones/verano/cap04/tower-of-hanoi/gen.py
La secuencia óptima es única, así que se compara exacto.
"""
import random
import sys

TITULO = "Tower of Hanoi"
URL = "https://cses.fi/problemset/task/2165"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 16


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    n = int(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 16]"


def respuesta(n):
    """Algoritmo iterativo clásico (otra idea que la recursión de ref): en los pasos impares el
    disco chico avanza cíclicamente (1→2→3 si n es par, 1→3→2 si es impar); en los pares se hace
    el único movimiento legal que no lo toca. Se simula y se verifica que termina todo en 3."""
    torres = {1: list(range(n, 0, -1)), 2: [], 3: []}
    ciclo = [1, 2, 3] if n % 2 == 0 else [1, 3, 2]
    chico = 0  # índice en ciclo de la torre donde está el disco 1
    movs = []
    for paso in range(1, 2**n):
        if paso % 2 == 1:
            a, b = ciclo[chico], ciclo[(chico + 1) % 3]
            chico = (chico + 1) % 3
        else:
            x, y = [t for t in (1, 2, 3) if t != ciclo[chico]]
            if not torres[x] or (torres[y] and torres[y][-1] < torres[x][-1]):
                x, y = y, x
            a, b = x, y
        assert not torres[b] or torres[b][-1] > torres[a][-1], "movimiento ilegal"
        torres[b].append(torres[a].pop())
        movs.append(f"{a} {b}")
    assert torres[3] == list(range(n, 0, -1)), "no terminó todo en la torre 3"
    return f"{len(movs)}\n" + "".join(m + "\n" for m in movs)


def aleatorio(r):
    """Input al azar para el stress test (la bruta hace BFS sobre 3^n estados)."""
    return f"{r.randint(1, 7)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "2\n", "3\n1 2\n1 3\n2 3\n")]
    fijos = [
        (1, "n = 1: un solo movimiento, 1 3"),
        (3, "n = 3: impar, el primer movimiento es 1 3"),
        (4, "n = 4: par, el primer movimiento es 1 2"),
        (8, "n = 8"),
        (15, "n = 15"),
        (MAXN, "n = 16: el máximo (65535 movimientos)"),
    ]
    for k, (n, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, f"{n}\n", respuesta(n)))
    for k, n in enumerate(r.sample([5, 6, 7, 9, 10, 11, 12, 13, 14], 3), 1):
        c.append((f"r{k}", "n al azar", f"{n}\n", respuesta(n)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
