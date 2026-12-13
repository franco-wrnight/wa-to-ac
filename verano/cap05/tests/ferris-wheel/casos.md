# Casos de prueba: Ferris Wheel (CSES 1090)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap05/ferris-wheel/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 13 B | sí |
| `b1` | n = 1 | 6 B | sí |
| `b2` | n = 2 y caben justo (suma = x) | 9 B | sí |
| `b3` | n = 2 y no caben juntos | 9 B | sí |
| `b4` | x = 1: todos pesan 1 y van solos | 10 B | sí |
| `b5` | a lo más 2 por góndola aunque quepan 3 por peso | 15 B | sí |
| `b6` | x = 10^9 con pesos cerca de 10^9 (sumar dos de ellos pasa de 2^31 - 1) | 56 B | sí |
| `b7` | emparejar el pesado con el más liviano, no con el más pesado que quepa | 15 B | sí |
| `r1` | chico al azar | 21 B | sí |
| `r2` | chico al azar | 36 B | sí |
| `r3` | chico al azar | 39 B | sí |
| `g1` | n = 2·10^5 al azar con x = 10^9 | 1.9 MB | no |
| `g2` | n = 2·10^5, todos pesan x: n góndolas | 391 KB | no |
| `g3` | n = 2·10^5, todos <= x/2: n/2 góndolas | 739 KB | no |
