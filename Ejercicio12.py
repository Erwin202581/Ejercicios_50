# Tabla de multiplicar

numero = 10  # variable número a multiplicar
multiplicador = 0  # Empezamos multiplicando por 1

print(f"Tabla de multiplicar del numero {numero} :\n")

while multiplicador <= 10:
    resultado = numero * multiplicador
    print(f"{numero} x {multiplicador} = {resultado}")
    multiplicador += 1
print()
print("Completado")
