# Fuerza bruta: recorre los 2^n subconjuntos de 1..n, cuenta los de suma total/2 y divide por 2
# (cada partición aparece dos veces: como A y como B). Solo para n chico.
n = int(input())
total = n * (n + 1) // 2
cuenta = 0
for mask in range(1 << n):
    if 2 * sum(i + 1 for i in range(n) if mask >> i & 1) == total:
        cuenta += 1
print(cuenta // 2 % (10**9 + 7))
