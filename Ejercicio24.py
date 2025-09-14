# Generador de contraseñas

import random
import string


def crear_clave(tamano=10, usar_mayusculas=True, usar_numeros=True, usar_simbolos=True):
    """
    Crea una clave aleatoria con los criterios seleccionados
    """
    caracteres = string.ascii_lowercase  # letras minúsculas

    if usar_mayusculas:
        caracteres += string.ascii_uppercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation  # todos los símbolos disponibles

    if not caracteres:
        return "Error: No se seleccionaron tipos de caracteres."

    clave = ''.join(random.choice(caracteres) for _ in range(tamano))
    return clave


def analizar_seguridad(clave):
    """
    Analiza la fortaleza de la clave en base a longitud y contenido
    """
    puntaje = 0
    detalles = []

    # Verificar longitud
    if len(clave) >= 12:
        puntaje += 2
        detalles.append("✔ Longitud excelente")
    elif len(clave) >= 8:
        puntaje += 1
        detalles.append("✔ Longitud aceptable")
    else:
        detalles.append("✖ Muy corta (menos de 8 caracteres)")

    # Verificar tipos de caracteres
    if any(c.islower() for c in clave):
        puntaje += 1
        detalles.append("✔ Contiene minúsculas")
    if any(c.isupper() for c in clave):
        puntaje += 1
        detalles.append("✔ Contiene mayúsculas")
    if any(c.isdigit() for c in clave):
        puntaje += 1
        detalles.append("✔ Contiene números")
    if any(c in string.punctuation for c in clave):
        puntaje += 1
        detalles.append("✔ Contiene símbolos")

    # Evaluar nivel
    if puntaje >= 5:
        nivel = "Muy fuerte"
    elif puntaje == 4:
        nivel = "Fuerte"
    elif puntaje == 3:
        nivel = "Moderada"
    else:
        nivel = "Débil"

    return nivel, detalles


# Pruebas
print(" GENERADOR Y EVALUADOR DE CLAVES")
print("=" * 45)

claves = [
    ("Clave larga con todo (16 caracteres)", crear_clave(16, True, True, True)),
    ("Clave básica (8 caracteres, sin símbolos)", crear_clave(8, True, True, False)),
    ("Clave débil (solo minúsculas)", crear_clave(6, False, False, False)),
]

for descripcion, clave in claves:
    nivel, detalles = analizar_seguridad(clave)
    print(f"\n {descripcion}")
    print(f"Clave generada: {clave}")
    print(f"Nivel de seguridad: {nivel}")
    print("Detalles:")
    for item in detalles:
        print(f" - {item}")
