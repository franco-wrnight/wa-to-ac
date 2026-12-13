# Casos de prueba: Roads not only in Berland (https://codeforces.com/problemset/problem/25/D)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap09/roads-not-only-in-berland/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 6 B | sí |
| `ex2` | ejemplo 2 del enunciado | 26 B | sí |
| `b1` | n = 3 en línea: ya es un árbol | 10 B | sí |
| `b2` | triángulo y una ciudad aislada | 14 B | sí |
| `b3` | clique de 5 (10 caminos) y 6 ciudades aisladas: 6 días | 43 B | sí |
| `b4` | dos ciclos separados | 30 B | sí |
| `r1` | chico al azar | 61 B | sí |
| `r2` | chico al azar | 97 B | sí |
| `r3` | chico al azar | 200 B | sí |
| `r4` | chico al azar | 34 B | sí |
| `g1` | n = 1000 al azar | 8 KB | no |
| `g2` | n = 1000: casi todos los caminos en una clique, muchos días | 5 KB | no |
| `g3` | n = 1000, árbol al azar: 0 días | 8 KB | sí |
