def contar_ocurrencias(lista):
    """
    Cuenta cuántas veces aparece cada elemento en una lista.
    Retorna un diccionario con el conteo.
    """
    conteo = {}
    print(f"\nLista a analizar: {lista}")
    print("Conteo en progreso:")
    for item in lista:
        if item in conteo:
            conteo[item] += 1
            print(f" {item}: ahora tiene {conteo[item]} ocurrencias")
        else:
            conteo[item] = 1
            print(f" {item}: primera vez registrado")
    return conteo


def elemento_mas_comun(conteo):
    """
    Retorna el elemento con mayor frecuencia y su cantidad.
    """
    if not conteo:
        return None, 0
    mas_repetido = max(conteo, key=conteo.get)
    return mas_repetido, conteo[mas_repetido]


def resumen_frecuencias(conteo):
    """
    Muestra un resumen con estadísticas de frecuencias.
    """
    print("\n" + "-" * 40)
    print("RESUMEN DE OCURRENCIAS")
    print("-" * 40)

    total = sum(conteo.values())
    distintos = len(conteo)
    print(f"Total de elementos analizados: {total}")
    print(f"Cantidad de elementos únicos: {distintos}\n")

    ordenado = sorted(conteo.items(), key=lambda x: x[1], reverse=True)

    print("Frecuencia por elemento:")
    for item, cantidad in ordenado:
        porcentaje = (cantidad / total) * 100
        barras = "*" * cantidad
        print(f"{item:>10}: {cantidad:>2} veces ({porcentaje:4.1f}%) {barras}")

    comun, veces = elemento_mas_comun(conteo)
    print(f"\nElemento más común: {comun} ({veces} veces)")

# ---------- Ejecución ----------


print("ANÁLISIS DE OCURRENCIAS EN LISTAS")
print("=" * 40)

# Ejemplo 1: lista de frutas
frutas = ["manzana", "pera", "uva", "manzana",
          "naranja", "uva", "manzana", "pera", "naranja"]
conteo_frutas = contar_ocurrencias(frutas)
resumen_frecuencias(conteo_frutas)

# Ejemplo 2: letras en una palabra
print("\n" + "=" * 50)
palabra = "estadistica"
caracteres = list(palabra)
print(f"\nAnalizando la palabra: '{palabra}'")
conteo_letras = contar_ocurrencias(caracteres)
resumen_frecuencias(conteo_letras)
