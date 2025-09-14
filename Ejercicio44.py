# Análisis básico de sentimiento

import re


def analizar_sentimiento_basico(texto):
    positivas = ['bueno', 'feliz', 'genial', 'excelente',
                 'maravilloso', 'positivo', 'alegre', 'fantástico']
    negativas = ['malo', 'triste', 'terrible', 'horrible',
                 'deprimente', 'negativo', 'enojado', 'frustrado']

    # Convertir a minúsculas y extraer palabras
    palabras = re.findall(r'\b\w+\b', texto.lower())

    # Contar coincidencias exactas
    puntuacion_positiva = sum(
        1 for palabra in palabras if palabra in positivas)
    puntuacion_negativa = sum(
        1 for palabra in palabras if palabra in negativas)

    if puntuacion_positiva > puntuacion_negativa:
        sentimiento = "Positivo"
    elif puntuacion_negativa > puntuacion_positiva:
        sentimiento = "Negativo"
    else:
        sentimiento = "Neutral"

    return {
        "sentimiento": sentimiento,
        "positivas": puntuacion_positiva,
        "negativas": puntuacion_negativa
    }


# Ejemplos
print(analizar_sentimiento_basico(
    "Hoy es un día excelente y muy feliz. Me siento genial."))
print(analizar_sentimiento_basico(
    "Estoy muy triste, enojado y el día es horrible."))
print(analizar_sentimiento_basico("El día está bien, pero nada especial."))
