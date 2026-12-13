# Casos de prueba: Interesting drink (https://codeforces.com/problemset/problem/706/B)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap06/interesting-drink/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 26 B | sí |
| `b1` | n = 1, q = 1: m justo igual al precio (cuenta: <= m) | 8 B | sí |
| `b2` | n = 1: m uno menos que el precio | 8 B | sí |
| `b3` | precios repetidos: m igual al repetido cuenta todas sus copias | 24 B | sí |
| `b4` | m = 10^9, muy por encima de cualquier precio | 44 B | sí |
| `b5` | todos los precios 10^5 y m = 1 | 36 B | sí |
| `r1` | chico al azar | 49 B | sí |
| `r2` | chico al azar | 37 B | sí |
| `r3` | chico al azar | 38 B | sí |
| `r4` | chico al azar | 63 B | sí |
| `g1` | n = q = 10^5 al azar | 1.2 MB | no |
| `g2` | n = q = 10^5, todos los precios iguales; consultas por debajo, justo y arriba | 1.3 MB | no |
