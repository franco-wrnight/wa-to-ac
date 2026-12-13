# Casos de prueba: Registration System (https://codeforces.com/problemset/problem/4/C)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap02/registration-system/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 29 B | sí |
| `ex2` | ejemplo 2 del enunciado | 40 B | sí |
| `b1` | n = 1 | 4 B | sí |
| `b2` | el mismo nombre 12 veces: el contador pasa a dos dígitos (a10, a11) | 27 B | sí |
| `b3` | nombres de 32 letras repetidos | 134 B | sí |
| `b4` | prefijos uno del otro: a, aa, aaa se cuentan por separado | 18 B | sí |
| `r1` | nombres cortos al azar con muchas repeticiones | 46 B | sí |
| `r2` | nombres cortos al azar con muchas repeticiones | 98 B | sí |
| `r3` | nombres cortos al azar con muchas repeticiones | 91 B | sí |
| `g1` | n = 10^5, siempre el mismo nombre "a" (contador hasta 99999) | 195 KB | no |
| `g2` | n = 10^5 nombres de 1 a 4 letras de {a, b, c} | 341 KB | no |
| `g3` | n = 1.5·10^4 nombres largos (31-32 letras) que comparten prefijo | 478 KB | no |
