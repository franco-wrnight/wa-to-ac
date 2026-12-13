# Casos de prueba: Hamiltonian Flights (CSES 1690)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap19/hamiltonian-flights/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 28 B | sí |
| `b1` | n = 2 con el vuelo 1 → 2 | 8 B | sí |
| `b2` | n = 2 con el vuelo al revés: 0 | 8 B | sí |
| `b3` | camino que pasa por n antes de terminar no cuenta | 16 B | sí |
| `b4` | vuelos repetidos: cada uno es una ruta distinta | 16 B | sí |
| `b5` | lazos (a = a) no sirven | 24 B | sí |
| `r1` | chico al azar | 101 B | sí |
| `r2` | chico al azar | 109 B | sí |
| `r3` | chico al azar | 93 B | sí |
| `r4` | chico al azar | 36 B | sí |
| `g1` | n = 20 completo (380 vuelos): 18! rutas, no cabe en int | 2 KB | sí |
| `g2` | n = 20, m = 400 = n^2 (con lazos): 18! rutas | 2 KB | sí |
| `g3` | n = 20 con 200 vuelos al azar | 1 KB | sí |
| `g4` | n = 20: solo hacia atrás más la cadena 1→2→…→20: exactamente 1 ruta | 1 KB | sí |
