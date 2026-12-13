"""Checker de Codeforces 25D — Roads not only in Berland: cualquier plan mínimo válido.

Simula día a día: el camino que cierras tiene que existir en ese momento y, al final, los
n - 1 caminos tienen que conectar todas las ciudades.
Uso (lo llama ./cses test): python3 checker.py input tu_salida salida_esperada
"""
import sys
from collections import Counter


def chequear(inp, salida, esperado):
    xs = list(map(int, inp.split()))
    n = xs[0]
    caminos = Counter()
    for a, b in zip(xs[1::2], xs[2::2]):
        caminos[(min(a, b), max(a, b))] += 1
    t_opt = int(esperado.split()[0])
    toks = salida.split()
    assert toks, "salida vacía"
    t = int(toks[0])
    assert t == t_opt, f"t = {t}, pero el mínimo es {t_opt}"
    assert len(toks) == 1 + 4 * t, f"se esperaban {t} líneas de 4 números ({1 + 4 * t} números) y hay {len(toks)}"
    for d in range(t):
        i, j, u, v = (int(x) for x in toks[1 + 4 * d: 5 + 4 * d])
        assert all(1 <= x <= n for x in (i, j, u, v)), f"día {d + 1}: ciudad fuera de [1, n]"
        e = (min(i, j), max(i, j))
        assert caminos[e] > 0, f"día {d + 1}: cierras el camino {i} {j}, que no existe"
        caminos[e] -= 1
        assert u != v, f"día {d + 1}: construyes un camino de {u} a sí misma"
        caminos[(min(u, v), max(u, v))] += 1
    p = list(range(n + 1))

    def find(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    for (a, b), k in caminos.items():
        if k:
            p[find(a)] = find(b)
    raiz = find(1)
    assert all(find(v) == raiz for v in range(1, n + 1)), "al final no se puede ir de cualquier ciudad a cualquier otra"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
    sys.exit(0)
