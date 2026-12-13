# Casos de prueba: Two Sets II (CSES 1093)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap12/two-sets-ii/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 2 B | sí |
| `b1` | n = 1: suma impar, 0 formas | 2 B | sí |
| `b2` | n = 2: suma impar | 2 B | sí |
| `b3` | n = 3: {1,2} y {3}, una sola forma (no contar dos veces) | 2 B | sí |
| `b4` | n = 4: {1,4} y {2,3} | 2 B | sí |
| `b5` | n = 5: suma 15 impar | 2 B | sí |
| `r1` | n chico al azar | 3 B | sí |
| `r2` | n chico al azar | 3 B | sí |
| `r3` | n chico al azar | 3 B | sí |
| `b6` | n = 40: la cuenta ya pasa 10^9+7 (hay que tomar módulo) | 3 B | sí |
| `g1` | n = 500 (el máximo): suma 125250, par | 4 B | sí |
| `g2` | n = 499: suma 124750, par | 4 B | sí |
| `g3` | n = 498: suma 124251 impar, respuesta 0 | 4 B | sí |
