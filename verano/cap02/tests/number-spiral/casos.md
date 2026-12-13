# Casos de prueba: Number Spiral (CSES 1071)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap02/number-spiral/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 14 B | sí |
| `b1` | toda la grilla 5x5 del enunciado | 103 B | sí |
| `b2` | esquinas y diagonal de capas pares e impares | 99 B | sí |
| `b3` | y = x = 10^9: la respuesta ~10^18 no cabe en int | 24 B | sí |
| `b4` | bordes de la capa 10^9 (par) y 10^9 - 1 (impar) | 143 B | sí |
| `r1` | consultas chicas al azar | 50 B | sí |
| `r2` | consultas chicas al azar | 94 B | sí |
| `r3` | consultas chicas al azar | 69 B | sí |
| `r4` | consultas grandes al azar | 401 B | sí |
| `g1` | t = 10^5 consultas de magnitudes variadas (hasta 10^9) | 1.1 MB | no |
