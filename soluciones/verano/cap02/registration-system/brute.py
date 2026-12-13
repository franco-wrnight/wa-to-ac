# Fuerza bruta: lo que dice el enunciado al pie de la letra. Guarda la base de datos completa;
# si el nombre está, prueba nombre1, nombre2, ... hasta el primero libre y también lo registra.
import sys

datos = sys.stdin.read().split("\n")
n = int(datos[0])
base = set()
out = []
for nombre in datos[1:n + 1]:
    if nombre not in base:
        base.add(nombre)
        out.append("OK")
    else:
        i = 1
        while nombre + str(i) in base:
            i += 1
        base.add(nombre + str(i))
        out.append(nombre + str(i))
print("\n".join(out))
