# Casos de prueba: Prefix Sum Queries (CSES 2166)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap10/prefix-sum-queries/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 47 B | sí |
| `b1` | n = 1 negativo: el prefijo vacío da 0 | 25 B | sí |
| `b2` | todos negativos: siempre 0 | 52 B | sí |
| `b3` | el mejor prefijo es todo el rango | 24 B | sí |
| `b4` | un negativo grande al inicio tapa un positivo enorme después | 100 B | sí |
| `b5` | suma de 3·10^9: no cabe en int | 65 B | sí |
| `r1` | chico al azar | 260 B | sí |
| `r2` | chico al azar | 311 B | sí |
| `r3` | chico al azar | 335 B | sí |
| `r4` | chico al azar | 243 B | sí |
| `g1` | n = 10^5 todos 10^9 (respuesta 10^14) y 4·10^4 consultas al azar | 1.7 MB | no |
| `g2` | n = 5·10^4 con valores chicos y 10^5 consultas al azar | 1.3 MB | no |
