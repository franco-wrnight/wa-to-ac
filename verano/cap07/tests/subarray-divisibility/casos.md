# Casos de prueba: Subarray Divisibility (CSES 1662)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap07/subarray-divisibility/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 12 B | sí |
| `b1` | n = 1: todo entero es divisible por 1 | 5 B | sí |
| `b2` | negativos: -1 % 3 en C++ da -1, no 2 (la trampa del libro) | 10 B | sí |
| `b3` | todos negativos | 14 B | sí |
| `b4` | ceros: todo subarreglo es divisible | 10 B | sí |
| `b5` | valores extremos ±10^9 alternados | 59 B | sí |
| `b6` | suma de prefijos que no cabe en int | 68 B | sí |
| `r1` | chico al azar con negativos | 16 B | sí |
| `r2` | chico al azar con negativos | 27 B | sí |
| `r3` | chico al azar con negativos | 39 B | sí |
| `r4` | chico al azar con negativos | 7 B | sí |
| `g1` | n = 2·10^5 al azar en [-10^9, 10^9] | 2.0 MB | no |
| `g2` | n = 2·10^5 puros ceros: respuesta n(n+1)/2 ~ 2·10^10 (no cabe en int) | 391 KB | no |
| `g3` | n = 2·10^4 todos -10^9: prefijos hasta -2·10^13 (y restos negativos) | 234 KB | no |
