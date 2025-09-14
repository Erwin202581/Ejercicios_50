# Generador de números primos

def es_numero_primo(n):
    """
    Determina si un número es primo con método básico.
    Un número primo solo tiene 2 divisores: 1 y él mismo.
    """
    if n < 2:
        return False

    print(f"Comprobando si {n} es un número primo:")
    for divisor in range(2, int(n**0.5) + 1):
        print(f" ¿{n} divisible entre {divisor}? ", end="")
        if n % divisor == 0:
            print(f"Sí, porque {n} ÷ {divisor} = {n // divisor}")
            return False
        else:
            print("No")
    print(f"{n} es un número primo.")
    return True


def obtener_primos_hasta(limite):
    """
    Usa el algoritmo de la Criba de Eratóstenes para encontrar todos los números primos hasta 'limite'.
    """
    print(f"\nBuscando primos hasta {limite} con Criba de Eratóstenes")
    posibles = [True] * (limite + 1)
    posibles[0:2] = [False, False]

    for base in range(2, int(limite**0.5) + 1):
        if posibles[base]:
            print(f"Eliminando múltiplos de {base}...")
            for multiplo in range(base * base, limite + 1, base):
                if posibles[multiplo]:
                    print(f" {multiplo} eliminado (múltiplo de {base})")
                    posibles[multiplo] = False

    primos = [i for i, es_primo in enumerate(posibles) if es_primo]
    return primos


def descomponer_en_primos(numero):
    """
    Realiza la descomposición en factores primos del número dado.
    """
    print(f"\nDescomponiendo {numero} en factores primos:")
    factores = []
    actual = 2
    while actual * actual <= numero:
        while numero % actual == 0:
            print(f"{numero} ÷ {actual} = {numero // actual}")
            factores.append(actual)
            numero //= actual
        actual += 1

    if numero > 1:
        factores.append(numero)
        print(f"Factor restante: {numero}")
    return factores


# ----------------- Pruebas ------------------

print("ANÁLISIS DE NÚMEROS PRIMOS")
print("=" * 40)

# Prueba 1: Verificación de primos
valores = [13, 18, 23]
print("1. Comprobación de números primos:")
for valor in valores:
    es_primo = es_numero_primo(valor)
    print()

# Prueba 2: Generación de primos con criba
print("2. Criba de Eratóstenes:")
print("-" * 30)
primos_20 = obtener_primos_hasta(20)
print(f"\nPrimos encontrados: {primos_20}")
print(f"Cantidad total: {len(primos_20)}")

# Prueba 3: Factorización
print("\n3. Descomposición en factores primos:")
print("-" * 30)
numero_a_descomponer = 84
factores = descomponer_en_primos(numero_a_descomponer)
expresion = " x ".join(str(f) for f in factores)
print(f"\n{numero_a_descomponer} = {expresion}")

# Verificación
producto = 1
for f in factores:
    producto *= f
print(f"Verificación: {expresion} = {producto}")
