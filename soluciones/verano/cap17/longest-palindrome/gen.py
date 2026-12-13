"""CSES 1111 — Longest Palindrome: validador, generador aleatorio y casos fijos.

Varias respuestas válidas (cualquier palíndromo de largo máximo): se verifica con checker.py.
Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap17/longest-palindrome soluciones/verano/cap17/longest-palindrome/brute.py \
        soluciones/verano/cap17/longest-palindrome/gen.py
"""
import random
import sys

TITULO = "Longest Palindrome"
URL = "https://cses.fi/problemset/task/1111"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6
LETRAS = set("abcdefghijklmnopqrstuvwxyz")


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert 1 <= len(lineas[0]) <= MAXN, f"largo {len(lineas[0])} fuera de [1, 10^6]"
    assert set(lineas[0]) <= LETRAS, "solo se permiten letras a-z"


def respuesta(s):
    """Manacher escrito aparte en Python: devuelve un palíndromo de largo máximo."""
    t = "#" + "#".join(s) + "#"
    m = len(t)
    d = [0] * m
    l, r = 0, -1
    for i in range(m):
        k = 1 if i > r else min(d[l + r - i], r - i + 1)
        while i - k >= 0 and i + k < m and t[i - k] == t[i + k]:
            k += 1
        d[i] = k
        k -= 1
        if i + k > r:
            l, r = i - k, i + k
    i = max(range(m), key=lambda j: d[j])
    L = d[i] - 1
    p = (i - L) // 2
    res = s[p:p + L]
    assert res == res[::-1] and len(res) >= 1
    return res + "\n"


def al_azar(r, n, letras):
    return "".join(r.choice(letras) for _ in range(n))


def aleatorio(r):
    """Input al azar para el stress test (pocas letras para que haya palíndromos largos)."""
    letras = r.choice(["a", "ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    return al_azar(r, r.randint(1, r.choice([5, 20, 60])), letras) + "\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "aybabtu\n", "bab\n")]

    def add(nombre, desc, s):
        c.append((nombre, desc, s + "\n", respuesta(s)))

    add("b1", "n = 1", "z")
    add("b2", "todas distintas: cualquier letra sirve (largo 1)", "abcdefg")
    add("b3", "palíndromo de largo par", "xabbay")
    add("b4", "todo el string es palíndromo", "racecar")
    add("b5", "el palíndromo más largo está al final", "abcdefgfedcbaxyzzyx" + "qwertytrewq" + "pmmmmmmmmmmmmmp")
    add("b6", "dos letras iguales al final", "abcdd")
    for k in range(1, 5):
        add(f"r{k}", "chico al azar en {a, b}", al_azar(r, r.randint(10, 60), "ab"))
    add("g1", "n = 10^6 (el máximo) al azar en {a, b}", al_azar(r, MAXN, "ab"))
    add("g2", "n = 5·10^5, todas a: la respuesta es el string completo", "a" * (MAXN // 2))
    medio = al_azar(r, 50000, "abc")
    add("g3", "n = 6·10^5 al azar (26 letras) con un palíndromo de 100 001 plantado",
        al_azar(r, 249999, "abcdefghijklmnopqrstuvwxyz") + medio + "z" + medio[::-1]
        + al_azar(r, 250000, "abcdefghijklmnopqrstuvwxyz"))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
