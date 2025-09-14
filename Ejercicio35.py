# Compresión de Texto (versión didáctica)

from collections import Counter


def comprimir_rle(texto):
    """
    Compresión básica usando Run-Length Encoding (RLE)
    Ejemplo: "aaabbc" → "3a2b1c"
    """
    if not texto:
        return ""

    resultado = []
    actual = texto[0]
    conteo = 1

    for char in texto[1:]:
        if char == actual:
            conteo += 1
        else:
            resultado.append(f"{conteo}{actual}")
            actual = char
            conteo = 1
    resultado.append(f"{conteo}{actual}")
    return ''.join(resultado)


def descomprimir_rle(texto_comprimido):
    """
    Descomprime un texto codificado con RLE
    Ejemplo: "3a2b1c" → "aaabbc"
    """
    resultado = []
    numero = ""
    for char in texto_comprimido:
        if char.isdigit():
            numero += char
        else:
            resultado.append(char * int(numero))
            numero = ""
    return ''.join(resultado)


def comprimir_por_frecuencia(texto, umbral=2):
    """
    Reemplaza palabras que se repiten muchas veces por códigos cortos
    Ideal para textos con palabras comunes.
    """
    palabras = texto.split()
    frecuencias = Counter(palabras)
    codigos = {}
    codigo_base = "@"

    # Crear códigos para palabras frecuentes
    index = 1
    for palabra, freq in frecuencias.items():
        if freq >= umbral:
            codigos[palabra] = f"{codigo_base}{index}"
            index += 1

    # Reemplazar en el texto
    comprimido = []
    for palabra in palabras:
        comprimido.append(codigos.get(palabra, palabra))

    return ' '.join(comprimido), codigos


def descomprimir_por_frecuencia(texto_comprimido, codigos):
    """Revierte la compresión por frecuencia"""
    # Invertir diccionario
    decodigos = {v: k for k, v in codigos.items()}
    palabras = texto_comprimido.split()
    resultado = [decodigos.get(p, p) for p in palabras]
    return ' '.join(resultado)

# --------------------------
# PRUEBA DEL PROGRAMA
# --------------------------


texto_original = "hola hola mundo mundo mundo hola mundo mundo mundo"
print("TEXTO ORIGINAL:")
print(texto_original)
print("-" * 40)

# Compresión por repetición (RLE)
rle = comprimir_rle(texto_original.replace(" ", ""))
print("Compresión RLE:")
print(rle)
print("Descompresión RLE:")
print(descomprimir_rle(rle))
print("-" * 40)

# Compresión por frecuencia
comprimido, codigos = comprimir_por_frecuencia(texto_original)
print("Compresión por frecuencia:")
print("Texto comprimido:", comprimido)
print("Códigos utilizados:", codigos)

restaurado = descomprimir_por_frecuencia(comprimido, codigos)
print("Texto restaurado:", restaurado)
