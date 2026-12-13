"""CSES 1622 — Creating Strings: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap04/creating-strings soluciones/verano/cap04/creating-strings/brute.py \
        soluciones/verano/cap04/creating-strings/gen.py
"""
import random
import string
import sys

TITULO = "Creating Strings"
URL = "https://cses.fi/problemset/task/1622"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 8


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    t = lineas[0]
    assert 1 <= len(t) <= MAXN, f"largo {len(t)} fuera de [1, 8]"
    assert all(ch in string.ascii_lowercase for ch in t), f"caracteres fuera de a-z: {t!r}"


def aleatorio(r):
    """Input al azar para el stress test (pocas letras distintas para forzar repetidos)."""
    letras = string.ascii_lowercase[: r.choice([1, 2, 3, 26])]
    return "".join(r.choice(letras) for _ in range(r.randint(1, 7))) + "\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    ex_out = ("20\naaabc\naaacb\naabac\naabca\naacab\naacba\nabaac\nabaca\nabcaa\nacaab\n"
              "acaba\nacbaa\nbaaac\nbaaca\nbacaa\nbcaaa\ncaaab\ncaaba\ncabaa\ncbaaa\n")
    c = [("ex", "ejemplo del enunciado", "aabac\n", ex_out)]
    fijos = [
        ("a", "una sola letra"),
        ("zzzzzzzz", "8 letras iguales: una sola permutación"),
        ("ba", "desordenado: hay que ordenar antes de next_permutation"),
        ("cba", "orden descendente: sin sort, next_permutation da solo 1"),
        ("abababab", "4 y 4: C(8,4) = 70 strings"),
        ("zyxwvuts", "8 letras distintas en orden inverso: 8! = 40320 (el máximo)"),
    ]
    for k, (t, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, t + "\n", None))
    for k in range(1, 4):
        t = "".join(r.choice("abcd") for _ in range(r.randint(4, 8)))
        c.append((f"r{k}", "string al azar de {a, b, c, d}", t + "\n", None))
    c.append(("g1", "8 letras distintas al azar: 40320 strings",
              "".join(r.sample(string.ascii_lowercase, 8)) + "\n", None))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
