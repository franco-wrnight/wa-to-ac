# Casos de prueba: Palindrome Queries (CSES 2420)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap17/palindrome-queries/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 42 B | sí |
| `b1` | n = 1: un caracter siempre es palíndromo | 24 B | sí |
| `b2` | consultas de largo 1 y 2 | 39 B | sí |
| `b3` | cambiar una letra por la misma | 34 B | sí |
| `b4` | romper y arreglar el palíndromo varias veces | 60 B | sí |
| `b5` | solo cambios menos una consulta al final | 31 B | sí |
| `r1` | chico al azar en {a, b} | 207 B | sí |
| `r2` | chico al azar en {a, b} | 127 B | sí |
| `r3` | chico al azar en {a, b} | 178 B | sí |
| `r4` | chico al azar en {a, b} | 238 B | sí |
| `g1` | n = 2·10^5, m = 8·10^4 al azar en {a, b}, consultas mayormente centradas | 1.2 MB | no |
| `g2` | n = 2·10^5 todas a, m = 4·10^4: consultas del string completo (todas YES) | 614 KB | no |
| `g3` | Thue–Morse de largo 2^17, m = 4·10^4: rompe el hashing con overflow natural (mod 2^64) | 671 KB | no |
