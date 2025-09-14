import re


def resumen_estructura(texto):
    """Devuelve un resumen estadístico del texto"""
    total_caracteres = len(texto)
    sin_espacios = len(texto.replace(" ", ""))
    total_palabras = len(texto.split())
    total_oraciones = len([s for s in texto.split('.') if s.strip()])
    total_parrafos = len([p for p in texto.split('\n\n') if p.strip()])

    return {
        "caracteres": total_caracteres,
        "sin_espacios": sin_espacios,
        "palabras": total_palabras,
        "oraciones": total_oraciones,
        "parrafos": total_parrafos
    }


def extraer_emails(texto):
    """Busca direcciones de correo en el texto"""
    patron = r'\b[\w\.-]+@[\w\.-]+\.\w+\b'
    return re.findall(patron, texto)


def extraer_telefonos(texto):
    """Busca patrones comunes de teléfonos"""
    formatos = [
        r'\d{3}-\d{3}-\d{4}',
        r'\(\d{3}\)\s?\d{3}-\d{4}',
        r'\b\d{10}\b'
    ]
    encontrados = []
    for f in formatos:
        encontrados += re.findall(f, texto)
    return encontrados


def detectar_sentimiento(texto):
    """Detecta sentimiento básico con palabras clave"""
    positivas = ['feliz', 'maravilloso', 'positivo',
                 'alegría', 'genial', 'increíble']
    negativas = ['triste', 'terrible', 'malo',
                 'horrible', 'decepcionado', 'enojado']

    texto_min = texto.lower()
    puntos_positivo = sum(1 for p in positivas if p in texto_min)
    puntos_negativo = sum(1 for n in negativas if n in texto_min)

    if puntos_positivo > puntos_negativo:
        return "positivo"
    elif puntos_negativo > puntos_positivo:
        return "negativo"
    else:
        return "neutral"


def palabras_frecuentes(texto, min_largo=4):
    """Retorna palabras repetidas de longitud mínima"""
    palabras = re.findall(r'\b\w+\b', texto.lower())
    filtro = [p for p in palabras if len(p) >= min_largo]
    conteo = {}
    for palabra in filtro:
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return {k: v for k, v in conteo.items() if v > 1}


def mostrar_estadisticas(resumen):
    """Imprime resumen de estadísticas"""
    print("\n--- ESTADÍSTICAS DEL TEXTO ---")
    print(f"Total de caracteres: {resumen['caracteres']}")
    print(f"Caracteres sin espacios: {resumen['sin_espacios']}")
    print(f"Número de palabras: {resumen['palabras']}")
    print(f"Oraciones detectadas: {resumen['oraciones']}")
    print(f"Párrafos: {resumen['parrafos']}")
    if resumen['oraciones']:
        promedio = resumen['palabras'] / resumen['oraciones']
        print(f"Promedio de palabras por oración: {promedio:.1f}")


def analizar_texto(texto):
    """Función principal que realiza todo el análisis"""
    print("ANÁLISIS DE TEXTO")
    print("=" * 30)

    datos = resumen_estructura(texto)
    mostrar_estadisticas(datos)

    emails = extraer_emails(texto)
    if emails:
        print("\nCorreos encontrados:")
        for correo in emails:
            print(f" - {correo}")

    telefonos = extraer_telefonos(texto)
    if telefonos:
        print("\nTeléfonos detectados:")
        for tel in telefonos:
            print(f" - {tel}")

    sentimiento = detectar_sentimiento(texto)
    print(f"\nSentimiento estimado: {sentimiento}")

    repetidas = palabras_frecuentes(texto)
    if repetidas:
        print("\nPalabras repetidas (min 4 letras):")
        for palabra, veces in repetidas.items():
            print(f" - {palabra}: {veces} veces")


# --------------------------
# PRUEBA DEL SISTEMA
# --------------------------
texto_ejemplo = """
Hola, mi nombre es Pedro. Puedes escribirme a pedro@example.com o llamarme al (123) 456-7890.
Estoy muy feliz con los resultados del proyecto. ¡Ha sido una experiencia maravillosa!

Si necesitas algo más, también puedes contactar a maria_lopez@correo.com o al 987-654-3210.
Este trabajo fue increíble, aunque hubo momentos difíciles.
"""

analizar_texto(texto_ejemplo)
