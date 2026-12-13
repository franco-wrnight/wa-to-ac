# Casos de prueba: Repetitions (CSES 1069)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap01/repetitions/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 9 B | sí |
| `b1` | n = 1 | 2 B | sí |
| `b2` | todas distintas: la respuesta es 1 | 5 B | sí |
| `b3` | todas iguales: la respuesta es n | 8 B | sí |
| `b4` | la racha más larga está al final (¿actualizas el máximo al salir del ciclo?) | 15 B | sí |
| `b5` | la racha más larga está al principio | 13 B | sí |
| `b6` | dos rachas empatadas | 11 B | sí |
| `b7` | alternada ACAC... de largo 1000: la respuesta es 1 | 1001 B | sí |
| `r1` | al azar con 2 letras | 19 B | sí |
| `r2` | al azar con 2 letras | 31 B | sí |
| `r3` | al azar con 2 letras | 48 B | sí |
| `r4` | al azar con 2 letras | 40 B | sí |
| `g1` | al azar, n = 50 000 | 49 KB | no |
| `g2` | n = 80 000 con una racha de 40 000 G en el medio | 78 KB | no |
| `g3` | n = 10^6 (el máximo), todas A: la respuesta es 10^6 | 977 KB | no |
| `g4` | n = 10^6 al azar | 977 KB | no |
