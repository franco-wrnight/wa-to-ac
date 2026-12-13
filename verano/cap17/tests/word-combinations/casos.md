# Casos de prueba: Word Combinations (CSES 1731)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap17/word-combinations/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 21 B | sí |
| `b1` | n = 1, la única palabra es el string | 6 B | sí |
| `b2` | n = 1 y ninguna palabra calza: 0 | 6 B | sí |
| `b3` | imposible: la última letra no está en ninguna palabra | 20 B | sí |
| `b4` | palabras más largas que el string | 22 B | sí |
| `b5` | aaaa con a, aa, aaa: composiciones de 4 con partes ≤ 3 (7) | 16 B | sí |
| `b6` | una palabra es prefijo de otra (el trie no debe cortar en la primera) | 27 B | sí |
| `r1` | chico al azar | 72 B | sí |
| `r2` | chico al azar | 39 B | sí |
| `r3` | chico al azar | 59 B | sí |
| `r4` | chico al azar | 52 B | sí |
| `g1` | n = 5000 de puras a, palabras a, aa, ..., a^1413 (casi 10^6 letras): módulo | 982 KB | no |
| `g2` | n = 5000 en {a, b} con ~10^5 palabras al azar de largo ≤ 19 | 1.0 MB | no |
| `g3` | n = 5000: (a^999 b)^5 con a, aa, ..., a^999 y b | 494 KB | no |
