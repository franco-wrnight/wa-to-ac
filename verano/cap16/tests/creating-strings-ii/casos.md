# Casos de prueba: Creating Strings II (CSES 1715)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap16/creating-strings-ii/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 6 B | sí |
| `b1` | una sola letra | 2 B | sí |
| `b2` | todas iguales: una sola forma | 8 B | sí |
| `b3` | 26 letras distintas: 26! módulo p | 27 B | sí |
| `b4` | largo 2000 con 2 letras: el número exacto es enorme | 2 KB | sí |
| `r1` | chico al azar | 5 B | sí |
| `r2` | chico al azar | 7 B | sí |
| `r3` | chico al azar | 7 B | sí |
| `g1` | largo 10^6 al azar con las 26 letras | 977 KB | no |
| `g2` | largo 10^6 todo 'a': 1 forma | 977 KB | no |
| `g3` | largo 10^6: medio millón de a y de b, y unas pocas otras letras | 977 KB | no |
