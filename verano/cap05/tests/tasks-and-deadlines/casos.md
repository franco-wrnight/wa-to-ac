# Casos de prueba: Tasks and Deadlines (CSES 1630)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap05/tasks-and-deadlines/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 17 B | sí |
| `b1` | n = 1 con recompensa positiva | 12 B | sí |
| `b2` | n = 1 con recompensa negativa (la respuesta puede ser negativa) | 12 B | sí |
| `b3` | ordenar por deadline es la trampa: aquí da menos que ordenar por duración | 13 B | sí |
| `b4` | duraciones iguales: el orden no importa | 18 B | sí |
| `r1` | chico al azar | 24 B | sí |
| `r2` | chico al azar | 34 B | sí |
| `r3` | chico al azar | 21 B | sí |
| `r4` | valores grandes al azar | 421 B | sí |
| `g1` | n = 2·10^5 con a = 10^6 y d = 1: respuesta ~ -2·10^16 (no cabe en int) | 1.9 MB | no |
| `g2` | n = 10^5 al azar con valores hasta 10^6 | 1.3 MB | no |
