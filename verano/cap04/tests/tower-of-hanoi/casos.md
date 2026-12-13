# Casos de prueba: Tower of Hanoi (CSES 2165)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap04/tower-of-hanoi/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 2 B | sí |
| `b1` | n = 1: un solo movimiento, 1 3 | 2 B | sí |
| `b2` | n = 3: impar, el primer movimiento es 1 3 | 2 B | sí |
| `b3` | n = 4: par, el primer movimiento es 1 2 | 2 B | sí |
| `b4` | n = 8 | 2 B | sí |
| `b5` | n = 15 | 3 B | no |
| `b6` | n = 16: el máximo (65535 movimientos) | 3 B | no |
| `r1` | n al azar | 2 B | sí |
| `r2` | n al azar | 2 B | sí |
| `r3` | n al azar | 3 B | no |
