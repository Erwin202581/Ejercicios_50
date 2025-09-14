# Sumador acumulativo

suma_total = 0       # Aquí guardaremos la suma
numero = 1           # Empezamos desde 1
limite = 100         # Hasta qué número sumar

print(" Sumando números del 1 al", limite, "...\n")

while numero <= limite:
    suma_total += numero  # Acumulamos la suma
    print(f" Sumando {numero} ➡ Total hasta ahora: {suma_total}")
    numero += 1  # Pasamos al siguiente número
print()
print("Resultado final:")
print(f"La suma de todos los números del 1 al {limite} es: {suma_total}")
