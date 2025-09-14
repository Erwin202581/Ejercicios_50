# Simulación de Rutas Aleatorias entre Ciudades

import random
import math


def generar_ciudades(n, rango_x=100, rango_y=100):
    """Genera 'n' ciudades con coordenadas aleatorias"""
    ciudades = []
    for _ in range(n):
        x = random.randint(0, rango_x)
        y = random.randint(0, rango_y)
        ciudades.append((x, y))
    return ciudades


def distancia(ciudad1, ciudad2):
    """Calcula la distancia euclidiana entre dos puntos"""
    x1, y1 = ciudad1
    x2, y2 = ciudad2
    return round(math.hypot(x2 - x1, y2 - y1), 2)


def calcular_ruta(ciudades, orden):
    """Calcula la distancia total para una ruta específica"""
    total = 0
    for i in range(len(orden)):
        actual = ciudades[orden[i]]
        siguiente = ciudades[orden[(i + 1) % len(orden)]]
        total += distancia(actual, siguiente)
    return round(total, 2)


def generar_ruta_aleatoria(num_ciudades):
    """Genera una ruta aleatoria como lista de índices"""
    ruta = list(range(num_ciudades))
    random.shuffle(ruta)
    return ruta


def encontrar_mejor_ruta(ciudades, intentos=1000):
    """Prueba muchas rutas aleatorias y guarda la mejor encontrada"""
    mejor_ruta = None
    mejor_distancia = float('inf')

    for intento in range(intentos):
        ruta = generar_ruta_aleatoria(len(ciudades))
        d = calcular_ruta(ciudades, ruta)
        if d < mejor_distancia:
            mejor_distancia = d
            mejor_ruta = ruta

        if intento % (intentos // 10) == 0:
            print(f"Intento {intento}: ruta {ruta}, distancia {d}")

    return mejor_ruta, mejor_distancia

# ---------------------------
# DEMO DEL PROGRAMA
# ---------------------------


print(" OPTIMIZACIÓN DE RUTA ALEATORIA")
print("=" * 40)

n_ciudades = 6
ciudades = generar_ciudades(n_ciudades)
print("\nCiudades generadas (coordenadas):")
for i, c in enumerate(ciudades):
    print(f"Ciudad {i}: {c}")

print("\nBuscando mejor ruta entre las ciudades...")
mejor_ruta, mejor_distancia = encontrar_mejor_ruta(ciudades, intentos=5000)

print("\n Mejor ruta encontrada:")
for i in mejor_ruta:
    print(f"  - Ciudad {i}: {ciudades[i]}")
print(f"Distancia total: {mejor_distancia} unidades")
