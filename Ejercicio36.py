# Verificar si un número es primo (método simple)
def es_primo_simple(numero):
    if numero < 2:
        return False
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            return False
    return True


# Prueba
print("¿17 es primo?", es_primo_simple(17))  # True
print("¿25 es primo?", es_primo_simple(25))  # False
