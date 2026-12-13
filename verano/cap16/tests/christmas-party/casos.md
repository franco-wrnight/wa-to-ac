# Casos de prueba: Christmas Party (CSES 1717)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap16/christmas-party/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 2 B | sí |
| `b1` | n = 1: nadie puede regalar, 0 formas | 2 B | sí |
| `b2` | n = 2: una sola forma (intercambiar) | 2 B | sí |
| `b3` | n = 3 | 2 B | sí |
| `b4` | n = 13: D_13 ya no cabe en int | 3 B | sí |
| `b5` | n = 21: D_21 ya no cabe en 64 bits | 3 B | sí |
| `r1` | n mediano al azar | 4 B | sí |
| `r2` | n mediano al azar | 6 B | sí |
| `g1` | n = 10^6 (el máximo) | 8 B | sí |
| `g2` | n = 10^6 - 1 (impar) | 7 B | sí |
