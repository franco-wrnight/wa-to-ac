"""Checker de AtCoder EDPC I — Coins: se acepta error absoluto de hasta 1e-9.

chequear(inp, salida, esperado) hace assert de que `salida` es un solo número a distancia
≤ 1e-9 de `esperado`. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import math
import sys

EPS = 1e-9


def chequear(inp, salida, esperado):
    tok, exp = salida.split(), esperado.split()
    assert len(tok) == 1, f"se esperaba un solo número y hay {len(tok)} tokens"
    x, y = float(tok[0]), float(exp[0])
    assert math.isfinite(x), f"{tok[0]} no es un número finito"
    # margen mínimo extra por el redondeo del propio valor esperado impreso
    assert abs(x - y) <= EPS + 1e-15, f"{tok[0]} está a {abs(x - y):.3g} de {exp[0]} (máx 1e-9)"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
