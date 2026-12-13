# Fuerza bruta: desde cada posición cuenta cuántas letras iguales siguen. O(n^2) en el peor caso.
s = input().strip()
mejor = 0
for i in range(len(s)):
    j = i
    while j < len(s) and s[j] == s[i]:
        j += 1
    mejor = max(mejor, j - i)
print(mejor)
