# Casos de prueba: Array Division (CSES 1085)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap06/array-division/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 14 B | sí |
| `b1` | n = 1, k = 1 | 6 B | sí |
| `b2` | k = 1: la respuesta es la suma total | 14 B | sí |
| `b3` | k = n: la respuesta es el máximo | 14 B | sí |
| `b4` | un elemento enorme domina: la respuesta es él aunque sobren partes | 23 B | sí |
| `b5` | todos iguales: 7 elementos en 3 partes -> 3 por parte | 18 B | sí |
| `b6` | k = 1 con 5 valores 10^9: la suma 5·10^9 no cabe en int | 59 B | sí |
| `b7` | k = 2 con 3 valores 10^9: la respuesta 2·10^9 no cabe en int | 37 B | sí |
| `r1` | chico al azar | 14 B | sí |
| `r2` | chico al azar | 27 B | sí |
| `r3` | chico al azar | 18 B | sí |
| `r4` | chico al azar | 9 B | sí |
| `r5` | chico al azar | 25 B | sí |
| `g1` | n = 2·10^5 con valores hasta 10^4, k al azar | 955 KB | no |
| `g2` | n = 2·10^5 valores 10^9, k = 1: respuesta 2·10^14 | 2.1 MB | no |
| `g3` | n = 2·10^4 valores 10^9, k = 3: respuesta ceil(n/3)·10^9 | 215 KB | no |
