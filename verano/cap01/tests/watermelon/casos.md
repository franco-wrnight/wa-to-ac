# Casos de prueba: Watermelon (https://codeforces.com/problemset/problem/4/A)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap01/watermelon/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 2 B | sí |
| `b1` | w = 1, el mínimo | 2 B | sí |
| `b2` | w = 2: es par, pero 1 + 1 son impares (la trampa del problema) | 2 B | sí |
| `b3` | w = 3: impar | 2 B | sí |
| `b4` | w = 4 = 2 + 2: el menor que sí se puede | 2 B | sí |
| `b5` | w = 5: impar | 2 B | sí |
| `b6` | w = 6 = 2 + 4 | 2 B | sí |
| `b7` | w = 99: impar grande | 3 B | sí |
| `b8` | w = 100, el máximo | 4 B | sí |
| `r1` | w al azar | 3 B | sí |
| `r2` | w al azar | 3 B | sí |
| `r3` | w al azar | 3 B | sí |
| `r4` | w al azar | 3 B | sí |
