# Distancia euclidiana entre dos puntos (ciudades)

import math


def calcular_distancia(ciudad1, ciudad2):
    x1, y1 = ciudad1
    x2, y2 = ciudad2
    return round(math.sqrt((x2 - x1)**2 + (y2 - y1)**2), 2)


print(calcular_distancia((0, 0), (3, 4)))  # 5.0
