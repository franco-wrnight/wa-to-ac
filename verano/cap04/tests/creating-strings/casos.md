# Casos de prueba: Creating Strings (CSES 1622)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap04/creating-strings/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 6 B | sí |
| `b1` | una sola letra | 2 B | sí |
| `b2` | 8 letras iguales: una sola permutación | 9 B | sí |
| `b3` | desordenado: hay que ordenar antes de next_permutation | 3 B | sí |
| `b4` | orden descendente: sin sort, next_permutation da solo 1 | 4 B | sí |
| `b5` | 4 y 4: C(8,4) = 70 strings | 9 B | sí |
| `b6` | 8 letras distintas en orden inverso: 8! = 40320 (el máximo) | 9 B | no |
| `r1` | string al azar de {a, b, c, d} | 6 B | sí |
| `r2` | string al azar de {a, b, c, d} | 8 B | sí |
| `r3` | string al azar de {a, b, c, d} | 9 B | sí |
| `g1` | 8 letras distintas al azar: 40320 strings | 9 B | no |
