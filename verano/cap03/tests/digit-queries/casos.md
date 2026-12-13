# Casos de prueba: Digit Queries (CSES 2431)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap03/digit-queries/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 10 B | sí |
| `b1` | k = 1 | 4 B | sí |
| `b2` | los primeros 30 dígitos uno por uno | 84 B | sí |
| `b3` | cambios de bloque: 9|10, 189|190 (100 empieza), 2889|2890 (1000 empieza) | 54 B | sí |
| `b4` | alrededor del inicio de cada bloque de d dígitos, d = 1..18 | 528 B | sí |
| `b5` | k = 10^18 y vecinos (el bloque de 17 dígitos; d·cnt ya no cabe en int) | 126 B | sí |
| `r1` | k chicos al azar | 94 B | sí |
| `r2` | k chicos al azar | 92 B | sí |
| `r3` | k de magnitudes variadas | 553 B | sí |
| `g1` | q = 1000 consultas grandes al azar | 18 KB | no |
| `g2` | q = 1000 consultas cerca de 10^18 | 19 KB | no |
