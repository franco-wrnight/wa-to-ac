# Fuerza bruta: cuenta las formas de partir una grilla de 2 columnas y n filas en rectángulos
# (los bloques). Busca la primera celda libre (fila por fila, de abajo hacia arriba) y prueba
# todos los rectángulos que tienen esa celda como esquina inferior izquierda y caben libres.
# Cada partición se cuenta exactamente una vez. Memoiza por el conjunto de celdas ocupadas.
import sys
from functools import lru_cache

MOD = 10**9 + 7


def contar(n):
    @lru_cache(maxsize=None)
    def f(ocupadas):  # bitmask: celda (fila i, columna j) = bit 2*i + j
        if ocupadas == (1 << (2 * n)) - 1:
            return 1
        k = 0
        while ocupadas >> k & 1:
            k += 1
        i, j = divmod(k, 2)
        total = 0
        for ancho in (1, 2):
            if j + ancho > 2:
                continue
            for alto in range(1, n - i + 1):
                celdas = [2 * (i + di) + (j + dj) for di in range(alto) for dj in range(ancho)]
                if any(ocupadas >> c & 1 for c in celdas):
                    break
                total += f(ocupadas | sum(1 << c for c in celdas))
        return total

    return f(0)


t, *ns = map(int, sys.stdin.read().split())
print("\n".join(str(contar(n) % MOD) for n in ns))
