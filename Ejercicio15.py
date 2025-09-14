# Juego de adivinanza con múltiples intentos

numero_secreto = 7
intentos_maximos = 3
intento_actual = 1

print("Entraste al juego de Adivinanza")
print(
    f"Solo tienes {intentos_maximos} intentos para adivinar el número del 1 al 10")

while intento_actual <= intentos_maximos:
    print(f"\n--- Intento {intento_actual} de {intentos_maximos} ---")

    # Ahora el jugador ingresa su número
    adivina = int(input("Ingresa tu número: "))

    if adivina == numero_secreto:
        print(f"¡GANASTE! El número era {numero_secreto}")
        break  # Salimos del bucle si acierta
    elif adivina < numero_secreto:
        print("El número es mayor")
    else:
        print("El número es menor")

    intento_actual += 1  # Pasamos al siguiente intento

# Si no acertó después de todos los intentos
if intento_actual > intentos_maximos and adivina != numero_secreto:
    print(f"\nSe acabaron los intentos. El número era {numero_secreto}")
