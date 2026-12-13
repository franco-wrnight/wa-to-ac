# Casos de prueba: Towers (CSES 1073)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap08/towers/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 12 B | sí |
| `b1` | n = 1 | 13 B | sí |
| `b2` | todos iguales: un cubo no va sobre otro del mismo tamaño | 10 B | sí |
| `b3` | estrictamente decreciente: una sola torre | 12 B | sí |
| `b4` | creciente: una torre por cubo | 12 B | sí |
| `b5` | hay que elegir la torre con el menor tope mayor, no cualquiera | 12 B | sí |
| `b6` | repetidos mezclados (upper_bound, no lower_bound) | 16 B | sí |
| `r1` | chico al azar | 11 B | sí |
| `r2` | chico al azar | 20 B | sí |
| `r3` | chico al azar | 26 B | sí |
| `r4` | chico al azar | 6 B | sí |
| `g1` | n = 2·10^5 al azar en [1, 10^9] | 1.9 MB | no |
| `g2` | n = 5·10^4 creciente: 5·10^4 torres | 282 KB | no |
| `g3` | n = 2·10^5 con valores en [1, 100]: muchísimos repetidos | 570 KB | no |
