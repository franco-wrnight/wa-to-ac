# Casos de prueba: Prime Multiples (CSES 2185)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap16/prime-multiples/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 9 B | sí |
| `b1` | n = 2, k = 1, a = 2 | 6 B | sí |
| `b2` | los 20 primos hasta 71 con n = 71: todos menos el 1 | 62 B | sí |
| `b3` | a_i = n (un solo múltiplo) | 8 B | sí |
| `b4` | n = 10^18, k = 1, a = 2: la respuesta 5·10^17 no cabe en int | 24 B | sí |
| `r1` | chico al azar | 75 B | sí |
| `r2` | chico al azar | 19 B | sí |
| `r3` | chico al azar | 51 B | sí |
| `g1` | n = 10^18 con los 20 primeros primos (2^20 subconjuntos) | 79 B | sí |
| `g2` | n = 10^18 con 20 primos cerca de 10^9: el producto de tres ya desborda 64 bits | 243 B | sí |
| `g3` | n = 10^18 con los 20 primos más grandes <= 10^18: cualquier producto de dos desborda | 403 B | sí |
