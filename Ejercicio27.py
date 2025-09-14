# Búsqueda binaria
def buscar_binariamente(lista, objetivo):
    """
    Realiza búsqueda binaria en una lista ordenada
    Devuelve la posición del elemento si se encuentra
    """
    inicio = 0
    fin = len(lista) - 1
    pasos = 0

    print(f"\nIniciando búsqueda binaria de {objetivo}")
    print(f"Lista: {lista}")

    while inicio <= fin:
        pasos += 1
        medio = (inicio + fin) // 2
        valor_medio = lista[medio]

        print(f"\nPaso {pasos}:")
        print(f" Intervalo actual: [{inicio} - {fin}]")
        print(f" Posición media: {medio} con valor {valor_medio}")

        if valor_medio == objetivo:
            print(f"Elemento encontrado en la posición {medio}")
            return medio
        elif valor_medio < objetivo:
            print(f"{valor_medio} es menor que {objetivo}, se busca a la derecha")
            inicio = medio + 1
        else:
            print(f"{valor_medio} es mayor que {objetivo}, se busca a la izquierda")
            fin = medio - 1

    print(f"\nEl elemento {objetivo} no está en la lista")
    print(f"Total de pasos: {pasos}")
    return -1


def buscar_secuencialmente(lista, objetivo):
    """
    Realiza búsqueda secuencial (lineal)
    Recorre uno por uno hasta encontrar el elemento
    """
    revisiones = 0
    for i in range(len(lista)):
        revisiones += 1
        if lista[i] == objetivo:
            return i, revisiones
    return -1, revisiones


# Datos de prueba
valores = [10, 15, 20, 25, 30, 35, 40, 45, 50]
elemento = 30

print("COMPARATIVA DE MÉTODOS DE BÚSQUEDA")
print("=" * 40)
print(f"Lista de prueba: {valores}")
print(f"Elemento a localizar: {elemento}")

# Búsqueda binaria
print("\n--- BÚSQUEDA BINARIA ---")
pos_binaria = buscar_binariamente(valores, elemento)

# Búsqueda secuencial
print("\n--- BÚSQUEDA SECUENCIAL ---")
pos_secuencial, revisiones = buscar_secuencialmente(valores, elemento)
if pos_secuencial != -1:
    print(f"Elemento encontrado en la posición {pos_secuencial}")
else:
    print("Elemento no encontrado")

print(f"Número de comparaciones en búsqueda secuencial: {revisiones}")

# Conclusión
print("\nConclusión:")
print("La búsqueda binaria es más eficiente en listas grandes ordenadas.")
