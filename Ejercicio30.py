# Sistema de recomendaciones
def comparar_preferencias(perfil1, perfil2):
    """
    Compara dos perfiles de preferencias.
    Devuelve una puntuación entre 0 y 1 indicando su similitud.
    """
    coincidencias = 0
    evaluaciones = 0

    for tema in perfil1:
        if tema in perfil2:
            evaluaciones += 1
            if perfil1[tema] == perfil2[tema]:
                coincidencias += 1

    if evaluaciones == 0:
        return 0
    return round(coincidencias / evaluaciones, 2)


def buscar_coincidencias(nombre_base, todos_los_perfiles, minimo=0.5):
    """
    Busca perfiles que se asemejen al perfil base.
    """
    base = todos_los_perfiles[nombre_base]
    resultados = []

    print(f"Analizando afinidad con el perfil de '{nombre_base}'")
    for nombre, perfil in todos_los_perfiles.items():
        if nombre != nombre_base:
            puntuacion = comparar_preferencias(base, perfil)
            print(f" Comparado con {nombre}: afinidad = {puntuacion}")
            if puntuacion >= minimo:
                resultados.append((nombre, puntuacion))

    resultados.sort(key=lambda x: x[1], reverse=True)
    return resultados


def sugerir_intereses(nombre_base, perfiles_similares, todos_los_perfiles):
    """
    Sugiere intereses nuevos basados en otros perfiles afines.
    """
    sugerencias = {}
    base = todos_los_perfiles[nombre_base]

    print(f"\nGenerando sugerencias para {nombre_base}:")
    for nombre_similar, afinidad in perfiles_similares:
        perfil_similar = todos_los_perfiles[nombre_similar]
        for interes, valor in perfil_similar.items():
            if interes not in base and valor:
                if interes not in sugerencias:
                    sugerencias[interes] = []
                sugerencias[interes].append((nombre_similar, afinidad))
                print(f" Sugerencia: {interes} (basado en {nombre_similar})")

    return sugerencias


# Base de perfiles
perfiles = {
    "Luis": {"aventura": True, "romance": False, "thriller": True, "fantasía": True},
    "Julia": {"aventura": True, "romance": True, "thriller": False, "fantasía": False},
    "Martín": {"aventura": False, "romance": False, "thriller": True, "fantasía": True},
    "Sofía": {"aventura": True, "romance": True, "thriller": True, "fantasía": False},
    "Clara": {"aventura": False, "romance": True, "thriller": False, "fantasía": True}
}

print("ANÁLISIS DE AFINIDAD ENTRE PERFILES")
print("=" * 45)
print("Perfiles disponibles:")
for nombre, perfil in perfiles.items():
    print(f"{nombre}: {perfil}")

# Seleccionar usuario base
usuario_consulta = "Luis"

# Buscar perfiles similares
similares = buscar_coincidencias(usuario_consulta, perfiles, minimo=0.4)

# Mostrar resultados
print(f"\nUsuarios con alta afinidad con {usuario_consulta}:")
for nombre, puntuacion in similares:
    print(f" - {nombre}: {puntuacion * 100:.0f}% afinidad")

# Generar recomendaciones
sugerencias = sugerir_intereses(usuario_consulta, similares, perfiles)

print("\n" + "=" * 30)
print("SUGERENCIAS PERSONALIZADAS")
print("=" * 30)
if sugerencias:
    for interes, fuente in sugerencias.items():
        nombres = ", ".join(n for n, _ in fuente)
        print(f"- {interes} recomendado por: {nombres}")
else:
    print("No hay nuevas sugerencias disponibles.")
