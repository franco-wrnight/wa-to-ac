"""Checker de CSES 1669 — Round Trip: cualquier ciclo válido sirve.

chequear(inp, salida, esperado) hace assert de que `salida` es correcta; de `esperado` (una
respuesta correcta) solo usa si existe un ciclo. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys


def chequear(inp, salida, esperado):
    d = list(map(int, inp.split()))
    n, m = d[0], d[1]
    tok, exp = salida.split(), esperado.split()
    if exp[0] == "IMPOSSIBLE":
        assert tok == ["IMPOSSIBLE"], "no hay ciclo: se esperaba IMPOSSIBLE"
        return
    assert tok and tok[0] != "IMPOSSIBLE", "sí hay un ciclo y dijiste IMPOSSIBLE"
    k = int(tok[0])
    c = [int(t) for t in tok[1:]]
    assert len(c) == k, f"dijiste {k} ciudades y hay {len(c)}"
    assert k >= 4, "el viaje debe pasar por al menos dos ciudades además de la inicial (k ≥ 4)"
    assert c[0] == c[-1], "el viaje debe empezar y terminar en la misma ciudad"
    assert all(1 <= x <= n for x in c), f"hay ciudades fuera de [1, {n}]"
    assert len(set(c[:-1])) == k - 1, "el viaje repite una ciudad (aparte de la inicial al final)"
    E = {(d[2 + 2 * i], d[3 + 2 * i]) for i in range(m)}
    for x, y in zip(c, c[1:]):
        assert (x, y) in E or (y, x) in E, f"no hay camino entre {x} y {y}"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
