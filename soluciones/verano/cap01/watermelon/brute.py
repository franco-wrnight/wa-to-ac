# Fuerza bruta: prueba todos los cortes a + (w - a) con ambas partes positivas.
w = int(input())
ok = any(a % 2 == 0 and (w - a) % 2 == 0 for a in range(1, w))
print("YES" if ok else "NO")
