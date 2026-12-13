# Casos de prueba: Missing Number (CSES 1083)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap01/missing-number/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 10 B | sí |
| `b1` | n = 2 y falta el 2 (el último) | 4 B | sí |
| `b2` | n = 2 y falta el 1 | 4 B | sí |
| `b3` | falta el 1, el resto ordenado | 22 B | sí |
| `b4` | falta n, el resto ordenado | 21 B | sí |
| `b5` | falta uno del medio, orden descendente | 18 B | sí |
| `r1` | n chico al azar | 24 B | sí |
| `r2` | n chico al azar | 94 B | sí |
| `r3` | n chico al azar | 129 B | sí |
| `r4` | n chico al azar | 135 B | sí |
| `g1` | n mediano al azar | 42 KB | no |
| `g2` | n = 46341: el menor n con n·(n+1) > 2^31 - 1 (overflow si usas int) | 261 KB | no |
| `g3` | n = 65536 y falta el 1: la suma de los datos ya no cabe en int | 373 KB | no |
| `g4` | n = 2·10^5 (el máximo), falta uno al azar | 1.2 MB | no |
