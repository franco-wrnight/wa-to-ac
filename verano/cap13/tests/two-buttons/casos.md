# Casos de prueba: Two Buttons (https://codeforces.com/problemset/problem/520/B)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap13/two-buttons/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 4 B | sí |
| `ex2` | ejemplo 2 del enunciado | 5 B | sí |
| `b1` | n = 1, m = 2: un ×2 | 4 B | sí |
| `b2` | n = 2, m = 1: un -1 | 4 B | sí |
| `b3` | n = 1, m = 10^4 | 8 B | sí |
| `b4` | n = 10^4, m = 1: solo restar | 8 B | sí |
| `b5` | m impar justo sobre n: conviene ×2 y después -1 | 4 B | sí |
| `b6` | n = 9999, m = 10^4 | 11 B | sí |
| `b7` | n = 3, m = 8: ¿restar primero o duplicar primero? | 4 B | sí |
| `b8` | m = 2^13 + 1 desde 1 | 7 B | sí |
| `r1` | al azar | 10 B | sí |
| `r2` | al azar | 10 B | sí |
| `r3` | al azar | 10 B | sí |
| `r4` | al azar | 10 B | sí |
| `r5` | al azar | 10 B | sí |
| `r6` | al azar | 10 B | sí |
