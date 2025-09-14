# Juego de la Vida - Crear tablero inicial

import random


def crear_tablero(filas, columnas, densidad=0.3):
    tablero = []
    for _ in range(filas):
        fila = [1 if random.random() < densidad else 0 for _ in range(columnas)]
        tablero.append(fila)
    return tablero


tablero = crear_tablero(5, 5)
for fila in tablero:
    print(fila)
