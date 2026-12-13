# Casos de prueba: Increasing Array (CSES 1094)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap01/increasing-array/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 12 B | sí |
| `b1` | n = 1: no hay nada que arreglar | 4 B | sí |
| `b2` | ya es creciente | 12 B | sí |
| `b3` | todos iguales (no decreciente basta) | 10 B | sí |
| `b4` | estrictamente decreciente chico | 12 B | sí |
| `b5` | n = 2 con el salto máximo | 15 B | sí |
| `b6` | n = 4: la respuesta 2 999 999 997 ya no cabe en int | 19 B | sí |
| `b7` | el máximo aparece tarde | 16 B | sí |
| `r1` | chico al azar | 11 B | sí |
| `r2` | chico al azar | 26 B | sí |
| `r3` | chico al azar | 29 B | sí |
| `r4` | chico al azar | 7 B | sí |
| `g1` | n = 5000 al azar | 48 KB | no |
| `g2` | n = 2·10^5: 10^9 y después puros 1 (respuesta ~2·10^14) | 391 KB | no |
| `g3` | n = 2·10^5 estrictamente decreciente: n, n-1, ..., 1 (respuesta ~2·10^10) | 1.2 MB | no |
