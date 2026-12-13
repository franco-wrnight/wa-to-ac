# Casos de prueba: Longest Palindrome (CSES 1111)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap17/longest-palindrome/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 8 B | sí |
| `b1` | n = 1 | 2 B | sí |
| `b2` | todas distintas: cualquier letra sirve (largo 1) | 8 B | sí |
| `b3` | palíndromo de largo par | 7 B | sí |
| `b4` | todo el string es palíndromo | 8 B | sí |
| `b5` | el palíndromo más largo está al final | 46 B | sí |
| `b6` | dos letras iguales al final | 6 B | sí |
| `r1` | chico al azar en {a, b} | 19 B | sí |
| `r2` | chico al azar en {a, b} | 31 B | sí |
| `r3` | chico al azar en {a, b} | 48 B | sí |
| `r4` | chico al azar en {a, b} | 40 B | sí |
| `g1` | n = 10^6 (el máximo) al azar en {a, b} | 977 KB | no |
| `g2` | n = 5·10^5, todas a: la respuesta es el string completo | 488 KB | no |
| `g3` | n = 6·10^5 al azar (26 letras) con un palíndromo de 100 001 plantado | 586 KB | no |
