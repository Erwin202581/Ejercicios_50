# Calculadora con descuentos

# Ingrese el valor de la compra
compra = int(input("Ingresa el valor de la compra: $"))


if compra > 100:  # Si compra mas de 100 tiene descuento
    # Calculo del porcentaje a desconar si cumple la condición
    descuento = (compra * 0.1)
    valorpagar = compra - descuento
    # Imprime el valor que debe cancelar con el descuento
    print(f"Tiene un descuento del 10% \n")
    print(f"Descuento aplicado ${descuento}\n")
    print(f"El valor de la compra es de: ${compra}\n")
    print(f"Valor y precio a pagar con descuento es de: ${valorpagar}")
else:
    # Imprime si no tiene descuento por la compra
    print("No tiene ningún descuento")
