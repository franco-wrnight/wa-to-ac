# Fuerza bruta: simula con enteros de Python, que no tienen overflow.
n = int(input())
seq = [n]
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    seq.append(n)
print(*seq)
