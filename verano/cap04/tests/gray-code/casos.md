# Casos de prueba: Gray Code (CSES 2205)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap04/gray-code/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 2 B | sí |
| `b1` | n = 1: 0 y 1 | 2 B | sí |
| `b2` | n = 3 | 2 B | sí |
| `b3` | n = 5: los ceros a la izquierda cuentan (cada línea tiene n caracteres) | 2 B | sí |
| `b4` | n = 10 | 3 B | no |
| `b5` | n = 16: el máximo (65536 líneas) | 3 B | no |
| `r1` | n al azar | 2 B | sí |
| `r2` | n al azar | 2 B | sí |
| `r3` | n al azar | 2 B | sí |
