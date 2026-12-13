# Casos de prueba: Permutations (CSES 1070)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap02/permutations/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 2 B | sí |
| `ex2` | ejemplo 2 del enunciado | 2 B | sí |
| `b1` | n = 1: la permutación "1" sí sirve (no hay vecinos) | 2 B | sí |
| `b2` | n = 2: NO SOLUTION | 2 B | sí |
| `b3` | n = 4: el menor n > 1 con solución (2 4 1 3); pares-luego-impares en otro orden falla | 2 B | sí |
| `b4` | n = 6 | 2 B | sí |
| `b5` | n = 7: impar | 2 B | sí |
| `r1` | n al azar | 3 B | sí |
| `r2` | n al azar | 4 B | sí |
| `r3` | n al azar | 3 B | sí |
| `g1` | n = 99999: grande e impar | 6 B | no |
| `g2` | n = 3·10^5: grande y par (salida de ~2 MB) | 7 B | no |
