# Casos de prueba: Traffic Lights (CSES 1163)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap08/traffic-lights/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 10 B | sí |
| `b1` | x = 2, un semáforo en el 1 | 6 B | sí |
| `b2` | semáforos pegados a los extremos | 9 B | sí |
| `b3` | dos tramos del mismo largo: al partir uno, el otro sigue (multiset, no set) | 9 B | sí |
| `b4` | todas las posiciones de 1 a x-1, en orden | 14 B | sí |
| `b5` | todas, en orden inverso | 14 B | sí |
| `b6` | x = 10^9 con semáforos en los extremos | 35 B | sí |
| `r1` | chico al azar | 28 B | sí |
| `r2` | chico al azar | 8 B | sí |
| `r3` | chico al azar | 32 B | sí |
| `r4` | chico al azar | 7 B | sí |
| `g1` | x = 10^9, n = 2·10^5 al azar | 1.9 MB | no |
| `g2` | x = 2·10^4 + 1 y todas las posiciones 1..2·10^4 en orden | 106 KB | no |
