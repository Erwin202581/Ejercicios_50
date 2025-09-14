# Detector de mayoría de edad

edad = int(input("Ingresa la edad: ")) # Variable ingreso de edad

if edad >= 18: # Condicional que indica si es mayor de 18
    print("Es mayor de edad") # Respuesta verdadera
    print("Ya puedes ejercer tu voto")
    print(f"Ya tienes {edad} años")
else:
    print("Aun  eres menor de edad") # REspuesta falsa
    print("No puedes ejercer tu voto")
    print(f"Aun tienes {edad} años")