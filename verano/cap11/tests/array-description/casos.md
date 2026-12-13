# Casos de prueba: Array Description (CSES 1746)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap11/array-description/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 10 B | sí |
| `b1` | n = 1 desconocido: m formas | 6 B | sí |
| `b2` | n = 1 conocido | 9 B | sí |
| `b3` | n = 1, m = 100 desconocido | 8 B | sí |
| `b4` | dos conocidos que difieren en 2: 0 formas | 8 B | sí |
| `b5` | conocidos imposibles de unir a la distancia dada | 13 B | sí |
| `b6` | m = 1: una sola forma | 14 B | sí |
| `b7` | todo conocido y válido | 16 B | sí |
| `b8` | bordes 1 y m conocidos | 16 B | sí |
| `r1` | chico al azar | 47 B | sí |
| `r2` | chico al azar | 10 B | sí |
| `r3` | chico al azar | 16 B | sí |
| `r4` | chico al azar | 65 B | sí |
| `g1` | n = 10^5, m = 100, todo desconocido (el número crece mucho: módulo) | 195 KB | no |
| `g2` | n = 10^5, m = 100, un valor conocido cada 1000 posiciones | 195 KB | no |
