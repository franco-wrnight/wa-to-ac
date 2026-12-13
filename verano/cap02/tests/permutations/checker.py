"""Checker de CSES 1070 — Permutations: cualquier permutación bonita es válida.

chequear(inp, salida, esperado) hace assert de que `salida` es correcta; `esperado` (una
respuesta correcta) solo dice si hay solución. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys


def chequear(inp, salida, esperado):
    n = int(inp.split()[0])
    tok, exp = salida.split(), esperado.split()
    if " ".join(exp) == "NO SOLUTION":
        assert " ".join(tok) == "NO SOLUTION", "no hay solución: se esperaba NO SOLUTION"
        return
    assert " ".join(tok) != "NO SOLUTION", f"sí hay solución para n = {n} y dijiste NO SOLUTION"
    assert len(tok) == n, f"se esperaban {n} números y hay {len(tok)}"
    p = [int(t) for t in tok]
    assert sorted(p) == list(range(1, n + 1)), "no es una permutación de 1..n"
    for i in range(n - 1):
        assert abs(p[i] - p[i + 1]) != 1, f"posiciones {i + 1} y {i + 2}: {p[i]} y {p[i + 1]} difieren en 1"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
