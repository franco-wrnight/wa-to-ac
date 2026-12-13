# Casos de prueba: List Removals (CSES 1749)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap10/list-removals/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 22 B | sí |
| `b1` | n = 1 | 15 B | sí |
| `b2` | siempre el primero: sale en orden | 22 B | sí |
| `b3` | siempre el último: sale al revés | 22 B | sí |
| `b4` | valores repetidos: importa la posición, no el valor | 26 B | sí |
| `r1` | chico al azar | 67 B | sí |
| `r2` | chico al azar | 31 B | sí |
| `r3` | chico al azar | 149 B | sí |
| `r4` | chico al azar | 195 B | sí |
| `g1` | n = 2·10^5 al azar (valores chicos, para que el archivo no pese tanto) | 1.7 MB | no |
| `g2` | n = 5·10^4, siempre el del medio | 553 KB | no |
