# Fuerza bruta: revisa uno por uno los números de [a, b]. Solo para rangos chicos.
a, b = map(int, input().split())
print(sum(all(x != y for x, y in zip(str(v), str(v)[1:])) for v in range(a, b + 1)))
