# Factorización prima de un número

def factorizacion_prima(numero):
    factores = []
    divisor = 2
    while divisor * divisor <= numero:
        while numero % divisor == 0:
            factores.append(divisor)
            numero //= divisor
        divisor += 1
    if numero > 1:
        factores.append(numero)
    return factores


print("Factores primos de 60:", factorizacion_prima(60))
