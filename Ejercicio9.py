# Adivinanza de números
# Juego de adivinanza


# El número que el jugador eligió
adivina = int(input("Ingresa un número mayor que 0 y menor de 10: "))
num = 5  # El número que hay que adivinar
print("**********Adivina el número secreto*********\n")
print("Tu adivinanza es:", adivina)
# Condicional que indica que el número debe ser mayor a 0 y menor a 10
if adivina == num and adivina > 0 and adivina < 10:
    print(f"Adivinaste el número, el numero es: {num} 👌😊")
elif adivina < num:
    # Imprime si debe poner un número menor
    print("El número debe ser mayor. Intenta con uno más grande")
else:
    # Imprime si debe poner un número mayor
    print("El número debe ser menor. Intenta con uno más pequeño")
