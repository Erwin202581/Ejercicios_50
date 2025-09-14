# Análisis básico de texto: conteo y estadísticas

def analizar_estructura(texto):
    estadisticas = {
        'caracteres_total': len(texto),
        'caracteres_sin_espacios': len(texto.replace(' ', '')),
        'palabras': len(texto.split()),
        'oraciones': len([s for s in texto.split('.') if s.strip()]),
        'párrafos': len([p for p in texto.split('\n\n') if p.strip()])
    }
    return estadisticas


texto = "Hola. Esto es un texto.\n\nTiene dos párrafos."
print(analizar_estructura(texto))
