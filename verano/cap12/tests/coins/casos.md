# Casos de prueba: Coins (https://atcoder.jp/contests/dp/tasks/dp_i)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap12/coins/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 17 B | sí |
| `ex2` | ejemplo 2 del enunciado | 7 B | sí |
| `ex3` | ejemplo 3 del enunciado | 27 B | sí |
| `b1` | N = 1, p = 0.01 | 7 B | sí |
| `b2` | N = 1, p = 0.99 | 7 B | sí |
| `b3` | todas 0.01: probabilidad diminuta (no imprimir en notación científica) | 58 B | sí |
| `b4` | todas 0.99: casi 1 | 58 B | sí |
| `r1` | chico al azar | 37 B | sí |
| `r2` | chico al azar | 47 B | sí |
| `r3` | chico al azar | 58 B | sí |
| `g1` | N = 2999, todas 0.50: exactamente 0.5 por simetría | 15 KB | no |
| `g2` | N = 2999, todas 0.49 (suma binomial exacta) | 15 KB | no |
| `g3` | N = 1001 al azar (comparado con DP en decimal de 50 dígitos) | 5 KB | sí |
