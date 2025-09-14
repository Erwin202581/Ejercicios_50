# Calcular similitud entre dos usuarios por gustos

def calcular_similitud(usuario1, usuario2):
    gustos_comunes = 0
    total_comparaciones = 0
    for categoria in usuario1:
        if categoria in usuario2:
            total_comparaciones += 1
            if usuario1[categoria] == usuario2[categoria]:
                gustos_comunes += 1
    if total_comparaciones == 0:
        return 0
    return round(gustos_comunes / total_comparaciones, 2)


u1 = {"acción": True, "comedia": True}
u2 = {"acción": True, "comedia": False}
print("Similitud:", calcular_similitud(u1, u2))
