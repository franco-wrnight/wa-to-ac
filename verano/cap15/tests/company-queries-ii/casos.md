# Casos de prueba: Company Queries II (CSES 1688)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap15/company-queries-ii/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 24 B | sí |
| `b1` | n = 1: la línea de jefes va vacía y la respuesta es 1 | 13 B | sí |
| `b2` | a = b, y uno es ancestro del otro | 38 B | sí |
| `b3` | estrella: todo par de hojas distintas da 1 | 32 B | sí |
| `b4` | árbol binario: profundidades distintas | 111 B | sí |
| `r1` | árbol chico al azar | 114 B | sí |
| `r2` | árbol chico al azar | 151 B | sí |
| `r3` | árbol chico al azar | 77 B | sí |
| `r4` | árbol chico al azar | 42 B | sí |
| `g1` | n = q = 2·10^5 al azar | 3.6 MB | no |
| `g2` | n = q = 2·10^5 camino 1-2-...-n: subir de a uno es O(nq) (respuesta min(a, b)) | 3.7 MB | no |
| `g3` | n = q = 2·10^5 dos cadenas de 10^5 colgando de 1 | 3.7 MB | no |
