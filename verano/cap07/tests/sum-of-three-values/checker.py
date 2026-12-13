"""Checker de CSES 1641 — Sum of Three Values (se acepta cualquier trío válido).

    python3 checker.py input tu_salida salida_esperada   # sale 0 si es válida, 1 si no
"""
import sys


def chequear(inp, salida, esperado):
    """assert de que `salida` es válida para `inp`; `esperado` dice si hay solución."""
    n, x, *a = map(int, inp.split())
    tok = salida.split()
    if esperado.split() == ["IMPOSSIBLE"]:
        assert tok == ["IMPOSSIBLE"], f"no hay solución, pero imprimiste {salida.strip()[:60]!r}"
        return
    assert tok != ["IMPOSSIBLE"], "sí hay solución, pero imprimiste IMPOSSIBLE"
    assert len(tok) == 3, f"se esperaban 3 posiciones y hay {len(tok)} tokens"
    p = [int(t) for t in tok]
    assert all(1 <= v <= n for v in p), f"posición fuera de [1, {n}]: {p}"
    assert len(set(p)) == 3, f"las posiciones deben ser distintas: {p}"
    s = sum(a[v - 1] for v in p)
    assert s == x, f"a[{p[0]}] + a[{p[1]}] + a[{p[2]}] = {s}, no {x}"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"respuesta inválida: {e}")
        sys.exit(1)
    sys.exit(0)
