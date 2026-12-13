# Casos de prueba: Static Range Sum Queries (CSES 1646)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap07/static-range-sum-queries/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 36 B | sí |
| `b1` | n = q = 1 | 10 B | sí |
| `b2` | rangos de largo 1 en los extremos (a = b = 1 y a = b = n) | 18 B | sí |
| `b3` | rango completo con 3 valores 10^9: 3·10^9 no cabe en int | 49 B | sí |
| `r1` | chico al azar | 32 B | sí |
| `r2` | chico al azar | 52 B | sí |
| `r3` | chico al azar | 61 B | sí |
| `r4` | chico al azar | 89 B | sí |
| `g1` | n = q = 2·10^4 al azar | 406 KB | no |
| `g2` | n = 2·10^5 (el máximo) valores 10^9, q = 5·10^4 rangos largos: sumas ~2·10^14 | 2.5 MB | no |
