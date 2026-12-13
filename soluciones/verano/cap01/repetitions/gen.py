"""CSES 1069 — Repetitions: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap01/repetitions soluciones/verano/cap01/repetitions/brute.py \
        soluciones/verano/cap01/repetitions/gen.py
"""
import itertools
import random
import sys

TITULO = "Repetitions"
URL = "https://cses.fi/problemset/task/1069"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert 1 <= len(lineas[0]) <= MAXN, f"largo {len(lineas[0])} fuera de [1, 10^6]"
    assert set(lineas[0]) <= set("ACGT"), "solo se permiten A, C, G y T"


def respuesta(adn):
    return f"{max(len(list(g)) for _, g in itertools.groupby(adn))}\n"


def al_azar(r, n, letras="ACGT"):
    return "".join(r.choice(letras) for _ in range(n))


def aleatorio(r):
    """Input al azar para el stress test (pocas letras distintas para que haya rachas largas)."""
    letras = r.choice(["A", "AC", "ACG", "ACGT"])
    return al_azar(r, r.randint(1, r.choice([5, 30])), letras) + "\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "ATTCGGGA\n", "3\n")]

    def add(nombre, desc, adn):
        c.append((nombre, desc, adn + "\n", respuesta(adn)))

    add("b1", "n = 1", "G")
    add("b2", "todas distintas: la respuesta es 1", "ACGT")
    add("b3", "todas iguales: la respuesta es n", "TTTTTTT")
    add("b4", "la racha más larga está al final (¿actualizas el máximo al salir del ciclo?)",
        "ACGTACCAGGGGGG")
    add("b5", "la racha más larga está al principio", "CCCCCCAGTTAC")
    add("b6", "dos rachas empatadas", "AACCCGTTTA")
    add("b7", "alternada ACAC... de largo 1000: la respuesta es 1", "AC" * 500)
    for k in range(1, 5):
        add(f"r{k}", "al azar con 2 letras", al_azar(r, r.randint(10, 60), "AT"))
    add("g1", "al azar, n = 50 000", al_azar(r, 50000))
    medio = al_azar(r, 20000) + "G" * 40000 + al_azar(r, 20000)
    add("g2", "n = 80 000 con una racha de 40 000 G en el medio", medio)
    add("g3", "n = 10^6 (el máximo), todas A: la respuesta es 10^6", "A" * MAXN)
    add("g4", "n = 10^6 al azar", al_azar(r, MAXN))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
