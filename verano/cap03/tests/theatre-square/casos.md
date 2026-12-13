# Casos de prueba: Theatre Square (https://codeforces.com/problemset/problem/1/A)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap03/theatre-square/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 6 B | sí |
| `b1` | todo 1 | 6 B | sí |
| `b2` | baldosa enorme para una plaza 1x1 | 15 B | sí |
| `b3` | a divide exacto a n y m (ceil mal hecho suma una de más) | 6 B | sí |
| `b4` | ninguno es múltiplo de a | 6 B | sí |
| `b5` | n = m = 10^9 y a = 1: la respuesta 10^18 no cabe en int | 24 B | sí |
| `b6` | n = m = 10^9, a = 2: 2.5·10^17 | 24 B | sí |
| `b7` | una sola fila de 10^9 baldosas (cabe en int, 10^9 <= 2^31 - 1) | 15 B | sí |
| `b8` | n = m = 10^9, a = 10^9 - 1: (n + a - 1) pasa de 2^31 - 1 | 32 B | sí |
| `b9` | multiplicación de dos ceil de ~3.3·10^8 | 23 B | sí |
| `r1` | valores chicos al azar | 9 B | sí |
| `r2` | valores chicos al azar | 9 B | sí |
| `r3` | valores chicos al azar | 11 B | sí |
| `r4` | valores grandes al azar | 26 B | sí |
| `r5` | valores grandes al azar | 25 B | sí |
| `r6` | valores grandes al azar | 26 B | sí |
