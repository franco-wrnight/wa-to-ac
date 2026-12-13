"""Checker de CSES 2205 — Gray Code: cualquier código de Gray de n bits es válido.

chequear(inp, salida, esperado) hace assert de que `salida` son los 2^n strings de n bits, sin
repetir, y que dos consecutivos difieren en exactamente un bit. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys


def chequear(inp, salida, esperado):
    n = int(inp.split()[0])
    tok = salida.split()
    assert len(tok) == 1 << n, f"se esperaban {1 << n} líneas y hay {len(tok)}"
    for i, t in enumerate(tok):
        assert len(t) == n and set(t) <= {"0", "1"}, f"línea {i + 1}: {t[:40]!r} no es un string de {n} bits"
    assert len(set(tok)) == len(tok), "hay strings repetidos"
    for i in range(len(tok) - 1):
        dif = sum(a != b for a, b in zip(tok[i], tok[i + 1]))
        assert dif == 1, f"líneas {i + 1} y {i + 2} ({tok[i]}, {tok[i + 1]}) difieren en {dif} bits"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
