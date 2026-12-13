# Casos de prueba: Xenia and Bit Operations (https://codeforces.com/problemset/problem/339/D)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap10/xenia-and-bit-operations/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 28 B | sí |
| `b1` | n = 1: un solo OR | 29 B | sí |
| `b2` | n = 3 (impar): la raíz es OR | 39 B | sí |
| `b3` | todos ceros, y después un solo bit alto | 66 B | sí |
| `b4` | valores máximos 2^30 - 1 | 73 B | sí |
| `r1` | chico al azar | 101 B | sí |
| `r2` | chico al azar | 230 B | sí |
| `r3` | chico al azar | 164 B | sí |
| `r4` | chico al azar | 162 B | sí |
| `g1` | n = 16, valores hasta 2^30, 2000 cambios (todo recalculado con numpy) | 669 KB | no |
| `g2` | n = 17, m = 10^5 (el máximo): recalcular todo en cada cambio no alcanza | 1.4 MB | no |
