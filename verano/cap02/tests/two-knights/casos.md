# Casos de prueba: Two Knights (CSES 1072)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap02/two-knights/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 2 B | sí |
| `b1` | n = 1: un tablero 1x1 no tiene dos casillas (0) | 2 B | sí |
| `b2` | n = 2: ningún par se ataca en 2x2 | 2 B | sí |
| `b3` | n = 3: el primer tablero con ataques | 2 B | sí |
| `b4` | n = 12 | 3 B | sí |
| `b5` | n = 216: k^4/2 ya pasa de 2^31 - 1 (overflow si usas int) | 4 B | sí |
| `b6` | n = 10^4: el máximo (respuesta ~5·10^15) | 6 B | no |
| `r1` | n al azar | 4 B | sí |
| `r2` | n al azar | 5 B | no |
| `r3` | n al azar | 4 B | sí |
