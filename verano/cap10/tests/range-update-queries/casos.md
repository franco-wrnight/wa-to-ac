# Casos de prueba: Range Update Queries (CSES 1651)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap10/range-update-queries/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 36 B | sí |
| `b1` | n = 1, q = 1: solo consultar | 10 B | sí |
| `b2` | n = 1: actualizar y consultar | 48 B | sí |
| `b3` | rangos que tocan los bordes 1 y n | 68 B | sí |
| `b4` | consultas de tipo 1 solamente salvo la última | 38 B | sí |
| `b5` | 3 sumas de 10^9 sobre 10^9: 4·10^9 ya no cabe en int | 107 B | sí |
| `r1` | chico al azar | 229 B | sí |
| `r2` | chico al azar | 307 B | sí |
| `r3` | chico al azar | 338 B | sí |
| `r4` | chico al azar | 291 B | sí |
| `g1` | n = 2·10^5, 6·10^4 consultas: 3·10^4 sumas de 10^9 a todo (valores ~3·10^13) | 1.3 MB | no |
| `g2` | n = 5·10^4 con x_i grandes, 5·10^4 consultas al azar | 1.2 MB | no |
