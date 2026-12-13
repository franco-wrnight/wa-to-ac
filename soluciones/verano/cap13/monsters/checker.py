"""Checker de CSES 1194 — Monsters: cualquier camino seguro de a lo más n·m pasos es válido.

chequear(inp, salida, esperado) hace assert de que `salida` es correcta; de `esperado` (una
respuesta correcta) solo usa si se puede escapar. Un camino es seguro si en cada paso t llegas a
la celda estrictamente antes que cualquier monstruo (que puede llegar en t' ≤ t y esperarte), y
termina en el borde. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys
from collections import deque


def chequear(inp, salida, esperado):
    d = inp.split()
    n, m = int(d[0]), int(d[1])
    g = "".join(d[2:2 + n])
    tok, exp = salida.split(), esperado.split()
    if exp[0] == "NO":
        assert tok == ["NO"], "no se puede escapar: se esperaba NO"
        return
    assert tok and tok[0] == "YES", "sí se puede escapar: se esperaba YES"
    assert len(tok) in (2, 3), "tras YES van el largo y el camino"
    largo = int(tok[1])
    camino = tok[2] if len(tok) == 3 else ""
    assert len(camino) == largo, f"dijiste largo {largo} pero el camino tiene {len(camino)} pasos"
    assert largo <= n * m, f"el camino puede tener a lo más n·m = {n * m} pasos"
    INF = float("inf")
    dm = [INF] * (n * m)
    q = deque(i for i, ch in enumerate(g) if ch == "M")
    for i in q:
        dm[i] = 0
    while q:
        u = q.popleft()
        x, y = divmod(u, m)
        for v, ok in ((u - m, x > 0), (u + m, x < n - 1), (u - 1, y > 0), (u + 1, y < m - 1)):
            if ok and dm[v] == INF and g[v] != "#":
                dm[v] = dm[u] + 1
                q.append(v)
    x, y = divmod(g.index("A"), m)
    movs = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    for t, c in enumerate(camino, 1):
        assert c in movs, f"paso {t}: {c!r} no es L, R, U ni D"
        x, y = x + movs[c][0], y + movs[c][1]
        assert 0 <= x < n and 0 <= y < m, f"paso {t}: te sales del mapa (ya habías escapado antes?)"
        assert g[x * m + y] != "#", f"paso {t}: chocas con una pared en ({x + 1}, {y + 1})"
        assert t < dm[x * m + y], (f"paso {t}: llegas a ({x + 1}, {y + 1}) en el tiempo {t} y un "
                                   f"monstruo puede estar ahí en el tiempo {dm[x * m + y]}")
    assert x in (0, n - 1) or y in (0, m - 1), f"el camino termina en ({x + 1}, {y + 1}), que no es borde"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
