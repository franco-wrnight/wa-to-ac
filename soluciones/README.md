# soluciones/ — ⚠ spoilers

Aquí están las soluciones de referencia de los ejercicios del libro. **No abras esta carpeta
mientras practicas**: tu código va en `verano/`, y los tests de `verano/**/tests/` ya traen las
salidas esperadas, así que no necesitas mirar nada de aquí para probarte.

Cada problema tiene su carpeta, que replica la ruta del ejercicio
(`verano/cap01/repetitions.cpp` → `soluciones/verano/cap01/repetitions/`):

| archivo | qué es |
|---|---|
| `ref.cpp` | solución de referencia: calcula las salidas esperadas |
| `brute.py` (o `.cpp`) | fuerza bruta obviamente correcta, lenta, sin trucos |
| `gen.py` | validador de restricciones, generador aleatorio y casos fijos (bordes y grandes) |

## Regenerar o verificar los tests

```bash
python3 scripts/gentests.py verano/cap01              # todo el capítulo
python3 scripts/gentests.py verano/cap01 weird        # un problema
python3 scripts/gentests.py verano/cap01 --check      # verifica sin escribir nada
```

Antes de escribir un solo `.out`, el script valida cada input contra las restricciones,
compara `ref` contra `brute` en 1000 inputs aleatorios, corre `ref` con sanitizers en los casos
fijos (un overflow con signo aborta) y exige que cada caso quede confirmado por la fuerza bruta
o por una respuesta conocida. Si algo falla, no escribe nada de ese problema.

## Usarlo para tu propio stress test

El `brute.py` y el `gen.py` de cada problema sirven para cazar el caso que rompe tu solución,
sin mirar `ref.cpp`:

```bash
./cses stress verano/cap01/repetitions \
    soluciones/verano/cap01/repetitions/brute.py soluciones/verano/cap01/repetitions/gen.py
```
