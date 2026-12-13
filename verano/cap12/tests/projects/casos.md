# Casos de prueba: Projects (CSES 1140)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap12/projects/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 26 B | sí |
| `b1` | n = 1, proyecto de un día | 8 B | sí |
| `b2` | uno termina el día que el otro empieza: se cruzan, no se pueden tomar ambos | 16 B | sí |
| `b3` | uno termina el día anterior al que empieza el otro: se pueden tomar ambos | 16 B | sí |
| `b4` | uno largo y caro contra varios cortos baratos que suman más | 29 B | sí |
| `b5` | tres proyectos de 10^9 disjuntos: la suma no cabe en int | 65 B | sí |
| `b6` | proyectos idénticos (mismo intervalo): solo uno | 20 B | sí |
| `b7` | días en los extremos 1 y 10^9 | 47 B | sí |
| `r1` | chico al azar | 45 B | sí |
| `r2` | chico al azar | 77 B | sí |
| `r3` | chico al azar | 97 B | sí |
| `r4` | chico al azar | 54 B | sí |
| `g1` | n = 2·10^5 al azar con días hasta 10^5 y ganancias chicas | 2.6 MB | no |
| `g2` | n = 2·10^4 al azar con todo hasta 10^9 (respuesta ~10^12) | 579 KB | no |
| `g3` | n = 10^4 disjuntos de ganancia 10^9: respuesta 10^13 | 214 KB | no |
