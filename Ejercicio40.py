# Recomendar contenido basado en usuarios similares

def recomendar_contenido(usuario_objetivo, usuarios_similares, base_usuarios):
    gustos_objetivo = base_usuarios[usuario_objetivo]
    recomendaciones = {}
    for nombre_similar, similitud in usuarios_similares:
        gustos_similar = base_usuarios[nombre_similar]
        for categoria, le_gusta in gustos_similar.items():
            if le_gusta and not gustos_objetivo.get(categoria, False):
                recomendaciones.setdefault(
                    categoria, []).append(nombre_similar)
    return recomendaciones


# Base de usuarios
usuarios = {
    "Ana": {"deportes": True, "musica": False, "cine": True},
    "Luis": {"deportes": True, "musica": True, "cine": False},
    "Maria": {"deportes": False, "musica": True, "cine": True},
    "Pedro": {"deportes": True, "musica": False, "cine": False}
}

# Función para encontrar usuarios similares


def encontrar_usuarios_similares(usuario_objetivo, base_usuarios):
    gustos_objetivo = base_usuarios[usuario_objetivo]
    similares = []
    for nombre, gustos in base_usuarios.items():
        if nombre == usuario_objetivo:
            continue
        similitud = sum(
            gustos[categoria] == gustos_objetivo.get(categoria, False)
            for categoria in gustos_objetivo
        )
        similares.append((nombre, similitud))
    similares.sort(key=lambda x: x[1], reverse=True)
    return similares


# Probar recomendaciones
similares = encontrar_usuarios_similares("Ana", usuarios)
recomendaciones = recomendar_contenido("Ana", similares, usuarios)

print("Recomendaciones para Ana:")
for categoria, recomendadores in recomendaciones.items():
    print(f" - {categoria} (recomendado por: {', '.join(recomendadores)})")
