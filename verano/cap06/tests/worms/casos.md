# Casos de prueba: Worms (https://codeforces.com/problemset/problem/474/B)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap06/worms/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 22 B | sí |
| `b1` | n = 1, a = 1, un solo gusano | 8 B | sí |
| `b2` | todos los montones de 1 gusano: la respuesta es q | 24 B | sí |
| `b3` | primero y último gusano de cada montón (bordes de los prefijos) | 27 B | sí |
| `b4` | n = 1 con 10^3 gusanos | 20 B | sí |
| `r1` | chico al azar | 17 B | sí |
| `r2` | chico al azar | 24 B | sí |
| `r3` | chico al azar | 45 B | sí |
| `r4` | chico al azar | 28 B | sí |
| `g1` | n = m = 10^5 al azar | 917 KB | no |
| `g2` | 1000 montones de 10^3 (suma 10^6, el máximo); consultas en los bordes | 678 KB | no |
