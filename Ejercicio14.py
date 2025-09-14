# Detector de números pares

num = 1
limite = 100
pares = 0

print("Números pares del 1 al 100:\n")

while num <= limite:
    if num % 2 == 0:
        print(f"{num} es número par")
        pares += 1  # Contamos el par
    num += 1  # Avanzamos siempre
print()
print(f"Se encontraron {pares} números pares entre 1 y 100.")
