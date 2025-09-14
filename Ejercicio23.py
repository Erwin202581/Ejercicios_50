# Herramientas para analizar frases

def contar_palabras_frase(frase):
    """Devuelve el número total de palabras en la frase"""
    palabras = frase.split()
    return len(palabras)


def contar_letras(frase, contar_espacios=True):
    """Cuenta la cantidad de caracteres en una frase"""
    if contar_espacios:
        return len(frase)
    else:
        return len(frase.replace(" ", ""))


def palabra_mas_larga(frase):
    """Devuelve la palabra más larga encontrada en la frase"""
    palabras = frase.split()
    mas_larga = max(palabras, key=len)
    return mas_larga


def es_frase_palindroma(frase):
    """Determina si una frase es palíndroma (se lee igual al revés)"""
    # Limpiar: quitar espacios, comas y puntos, y pasar a minúsculas
    frase_limpia = frase.lower().replace(" ", "").replace(",", "").replace(".", "")
    return frase_limpia == frase_limpia[::-1]


# Probando las funciones
texto = "La inteligencia artificial está cambiando el mundo"
print("HERRAMIENTAS DE ANÁLISIS DE FRASES")
print(f"Frase analizada: '{texto}'")
print("-" * 50)
print(f"Número de palabras: {contar_palabras_frase(texto)}")
print(f"Número de letras (con espacios): {contar_letras(texto)}")
print(f"Número de letras (sin espacios): {contar_letras(texto, False)}")
print(f"Palabra más larga: '{palabra_mas_larga(texto)}'")
print(f"¿Es una frase palíndroma?: {es_frase_palindroma(texto)}")

# Probar con una frase palíndroma real
ejemplo = "Dábale arroz a la zorra el abad"
print(f"\nProbando frase palíndroma: '{ejemplo}'")
print(f"¿Es palíndroma?: {es_frase_palindroma(ejemplo)}")
