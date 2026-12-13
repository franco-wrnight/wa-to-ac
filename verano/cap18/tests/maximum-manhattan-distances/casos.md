# Casos de prueba: Maximum Manhattan Distances (CSES 3410)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap18/maximum-manhattan-distances/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 22 B | sí |
| `b1` | n = 1: la respuesta es 0 | 25 B | sí |
| `b2` | esquinas opuestas: 4·10^9 no cabe en int | 94 B | sí |
| `b3` | la otra diagonal (solo x - y la detecta) | 48 B | sí |
| `b4` | puntos en una recta horizontal | 30 B | sí |
| `b5` | el máximo no cambia al agregar puntos interiores | 24 B | sí |
| `r1` | chico al azar | 60 B | sí |
| `r2` | chico al azar | 35 B | sí |
| `r3` | chico al azar | 144 B | sí |
| `r4` | chico al azar | 67 B | sí |
| `g1` | n = 7·10^4 al azar con coordenadas hasta 10^9 | 1.4 MB | no |
| `g2` | n = 2·10^4 chicos y las esquinas al final (4·10^9) | 288 KB | no |
