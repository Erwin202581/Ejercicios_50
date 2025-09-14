# Organizador de lista
# Lista original
import random
colores = ["azul", "rojo", "verde", "amarillo",
           "morado", "naranja", "rosado", "gris"]

print("Lista original:", colores)
print("Cantidad de elementos:", len(colores))

# Crear copias para no modificar la original
colores_ascendente = colores.copy()
colores_descendente = colores.copy()

# Ordenar de A a Z
colores_ascendente.sort()
print("\nOrden alfabético (A-Z):", colores_ascendente)

# Ordenar de Z a A
colores_descendente.sort(reverse=True)
print("Orden alfabético inverso (Z-A):", colores_descendente)

# Mezclar aleatoriamente
colores_mezclados = colores.copy()
random.shuffle(colores_mezclados)
print("Colores mezclados:", colores_mezclados)

# Invertir el orden actual
colores_invertidos = colores.copy()
colores_invertidos.reverse()
print("Orden invertido:", colores_invertidos)

# Confirmar que la lista original sigue igual
print("\nLista original (sin cambios):", colores)
