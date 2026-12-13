"""Checker de School Dance (CSES 1696): cualquier emparejamiento máximo vale, en cualquier orden.

Uso con ./cses test: python3 checker.py input tu_salida salida_esperada  (sale 0 si es válida).
"""
import sys


def chequear(inp, salida, esperado):
    d = list(map(int, inp.split()))
    k = d[2]
    posibles = {(d[3 + 2 * i], d[4 + 2 * i]) for i in range(k)}
    r_opt = int(esperado.split()[0])
    t = salida.split()
    r = int(t[0])
    assert r == r_opt, f"formaste {r} parejas, pero el máximo es {r_opt}"
    assert len(t) == 1 + 2 * r, f"se esperaban {r} parejas después de r"
    ninos, ninas = set(), set()
    for i in range(r):
        a, b = int(t[1 + 2 * i]), int(t[2 + 2 * i])
        assert (a, b) in posibles, f"el niño {a} y la niña {b} no quieren bailar juntos"
        assert a not in ninos, f"el niño {a} aparece en dos parejas"
        assert b not in ninas, f"la niña {b} aparece en dos parejas"
        ninos.add(a)
        ninas.add(b)


if __name__ == "__main__":
    leer = lambda p: open(p).read()
    try:
        chequear(leer(sys.argv[1]), leer(sys.argv[2]), leer(sys.argv[3]))
    except (AssertionError, ValueError, IndexError) as e:
        print(e)
        sys.exit(1)
