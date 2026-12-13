"""Checker de Longest Palindrome (CSES 1111): cualquier palíndromo de largo máximo vale.

Uso con ./cses test: python3 checker.py input tu_salida salida_esperada  (sale 0 si es válida).
"""
import sys


def chequear(inp, salida, esperado):
    s = inp.split()[0]
    toks = salida.split()
    assert len(toks) == 1, f"se esperaba un solo string y hay {len(toks)} tokens"
    t = toks[0]
    (e,) = esperado.split()
    assert len(t) == len(e), f"largo {len(t)}, pero el palíndromo más largo mide {len(e)}"
    assert t == t[::-1], f"{t[:50]!r} no es palíndromo"
    assert t in s, f"{t[:50]!r} no es substring del input"


if __name__ == "__main__":
    leer = lambda p: open(p).read()
    try:
        chequear(leer(sys.argv[1]), leer(sys.argv[2]), leer(sys.argv[3]))
    except (AssertionError, ValueError, IndexError) as e:
        print(e)
        sys.exit(1)
