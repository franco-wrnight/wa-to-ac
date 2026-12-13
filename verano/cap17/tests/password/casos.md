# Casos de prueba: Password (https://codeforces.com/problemset/problem/126/B)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap17/password/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | primer ejemplo del enunciado | 16 B | sí |
| `ex2` | segundo ejemplo del enunciado | 8 B | sí |
| `b1` | n = 1 | 2 B | sí |
| `b2` | n = 2: aa (no hay medio) | 3 B | sí |
| `b3` | n = 3: aaa | 4 B | sí |
| `b4` | el borde más largo no aparece en el medio, pero uno más corto sí | 10 B | sí |
| `b5` | el único borde (aab) no aparece en el medio | 8 B | sí |
| `b6` | trampa: el borde largo aparece en el medio solo pegado al final | 10 B | sí |
| `b7` | sin bordes | 8 B | sí |
| `r1` | chico: repeticiones de un patrón con ruido | 50 B | sí |
| `r2` | chico: repeticiones de un patrón con ruido | 43 B | sí |
| `r3` | chico: repeticiones de un patrón con ruido | 17 B | sí |
| `r4` | chico: repeticiones de un patrón con ruido | 43 B | sí |
| `g1` | n = 5·10^5, todas a: la respuesta es a^(n-2) | 488 KB | no |
| `g2` | n ≈ 5·10^5: patrón de 500 letras repetido, con un cambio en el medio | 488 KB | no |
| `g3` | n = 10^6 (el máximo) al azar en {a, b} | 977 KB | no |
