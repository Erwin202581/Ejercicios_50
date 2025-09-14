# Calculadora con funciones

# Calculadora con funciones personalizadas

def suma(a, b):
    """Devuelve la suma de dos valores"""
    return a + b


def resta(a, b):
    """Devuelve la resta de dos valores"""
    return a - b


def producto(a, b):
    """Devuelve la multiplicación de dos valores"""
    return a * b


def division(a, b):
    """Devuelve la división si el divisor no es cero"""
    if b != 0:
        return a / b
    else:
        return "Error: División entre cero no permitida"


def modulo(a, b):
    """Devuelve el resto de la división"""
    if b != 0:
        return a % b
    else:
        return "Error: No se puede calcular el módulo con divisor cero"


# Probando la calculadora
x = 18
y = 5

print("=== CALCULADORA FUNCIONAL ===")
print(f"Números seleccionados: {x} y {y}")
print("-" * 35)
print(f"{x} + {y} = {suma(x, y)}")
print(f"{x} - {y} = {resta(x, y)}")
print(f"{x} * {y} = {producto(x, y)}")
print(f"{x} / {y} = {division(x, y)}")
print(f"{x} % {y} = {modulo(x, y)}")

# Prueba de error: división y módulo entre cero
print(f"{x} / 0 = {division(x, 0)}")
print(f"{x} % 0 = {modulo(x, 0)}")
