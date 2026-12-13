# Casos de prueba: Common Divisors (CSES 1081)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap16/common-divisors/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 14 B | sí |
| `b1` | n = 2, los dos iguales a 10^6: un número repetido es su propio gcd | 18 B | sí |
| `b2` | n = 2, coprimos: la respuesta es 1 | 17 B | sí |
| `b3` | todos 1 | 10 B | sí |
| `b4` | el mayor gcd no involucra al máximo del arreglo | 31 B | sí |
| `b5` | uno es múltiplo del otro | 20 B | sí |
| `r1` | chico al azar | 25 B | sí |
| `r2` | chico al azar | 22 B | sí |
| `r3` | chico al azar | 55 B | sí |
| `r4` | chico al azar | 63 B | sí |
| `g1` | n = 2·10^5 al azar hasta 10^6 | 1.3 MB | no |
| `g2` | n = 2·10^5: primos grandes distintos, unos y el par 666662, 999993 (probar pares es cuadrático) | 571 KB | no |
| `g3` | n = 2·10^5: los 78 498 primos hasta 10^6 y el resto unos: la respuesta es 1 (hay que bajar hasta d = 1) | 763 KB | no |
