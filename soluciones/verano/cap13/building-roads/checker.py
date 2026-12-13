"""Checker de CSES 1666 — Building Roads: cualquier conjunto mínimo de caminos nuevos es válido.

chequear(inp, salida, esperado) hace assert de que `salida` es correcta; de `esperado` (una
respuesta correcta) solo usa k, el mínimo de caminos. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys


def chequear(inp, salida, esperado):
    d = list(map(int, inp.split()))
    n, m = d[0], d[1]
    tok = [int(t) for t in salida.split()]
    k_min = int(esperado.split()[0])
    assert tok, "salida vacía"
    k = tok[0]
    assert k == k_min, f"el mínimo es {k_min} caminos y dijiste {k}"
    assert len(tok) == 1 + 2 * k, f"se esperaban {k} caminos (2 números cada uno) y hay {len(tok) - 1} números"
    padre = list(range(n + 1))

    def raiz(x):
        while padre[x] != x:
            padre[x] = padre[padre[x]]
            x = padre[x]
        return x

    for i in range(m):
        padre[raiz(d[2 + 2 * i])] = raiz(d[3 + 2 * i])
    for i in range(k):
        a, b = tok[1 + 2 * i], tok[2 + 2 * i]
        assert 1 <= a <= n and 1 <= b <= n, f"camino {i + 1}: ciudad fuera de [1, {n}]"
        assert a != b, f"camino {i + 1}: une la ciudad {a} consigo misma"
        padre[raiz(a)] = raiz(b)
    r1 = raiz(1)
    for v in range(2, n + 1):
        assert raiz(v) == r1, f"con tus caminos la ciudad {v} sigue sin conectarse con la 1"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
