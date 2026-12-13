# Casos de prueba: Good Substrings (https://codeforces.com/problemset/problem/271/D)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap17/good-substrings/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | primer ejemplo del enunciado | 36 B | sí |
| `ex2` | segundo ejemplo del enunciado | 40 B | sí |
| `b1` | n = 1, letra mala y k = 0: 0 | 31 B | sí |
| `b2` | n = 1, letra buena | 31 B | sí |
| `b3` | todas buenas: cuenta todos los substrings distintos | 36 B | sí |
| `b4` | todas malas, k = |s| | 35 B | sí |
| `b5` | aaaa...: muchas repeticiones, distintos = n | 80 B | sí |
| `r1` | chico al azar | 48 B | sí |
| `r2` | chico al azar | 86 B | sí |
| `r3` | chico al azar | 41 B | sí |
| `r4` | chico al azar | 61 B | sí |
| `g1` | n = 1500 al azar, todas buenas: ~1.1·10^6 substrings distintos | 1 KB | sí |
| `g2` | n = 1500 al azar en {a, b}, a buena, b mala, k = 700 | 1 KB | sí |
| `g3` | n = 1500, todas a y mala, k = 1500 (respuesta 1500) | 1 KB | sí |
