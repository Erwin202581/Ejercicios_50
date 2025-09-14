# Juego de la Vida - Aplicar reglas para siguiente generación

import random


def crear_tablero(filas, columnas, densidad=0.3):
    """Crea un tablero con células vivas (1) y muertas (0)"""
    tablero = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            celula = 1 if random.random() < densidad else 0
            fila.append(celula)
        tablero.append(fila)
    return tablero


def contar_vecinos_vivos(tablero, fila, columna):
    """Cuenta los vecinos vivos alrededor de una célula"""
    filas = len(tablero)
    columnas = len(tablero[0])
    vecinos_vivos = 0

    for i in range(fila - 1, fila + 2):
        for j in range(columna - 1, columna + 2):
            if (i == fila and j == columna) or i < 0 or j < 0 or i >= filas or j >= columnas:
                continue
            vecinos_vivos += tablero[i][j]
    return vecinos_vivos


def siguiente_generacion(tablero):
    filas = len(tablero)
    columnas = len(tablero[0])
    nuevo_tablero = [[0]*columnas for _ in range(filas)]

    for i in range(filas):
        for j in range(columnas):
            vecinos = contar_vecinos_vivos(tablero, i, j)
            if tablero[i][j] == 1:
                if vecinos < 2 or vecinos > 3:
                    nuevo_tablero[i][j] = 0
                else:
                    nuevo_tablero[i][j] = 1
            else:
                if vecinos == 3:
                    nuevo_tablero[i][j] = 1
    return nuevo_tablero


# Prueba del Juego de la Vida
tablero_inicial = crear_tablero(5, 5, 0.5)

print("Tablero inicial:")
for fila in tablero_inicial:
    print(fila)

print("\nSiguiente generación:")
tablero_siguiente = siguiente_generacion(tablero_inicial)
for fila in tablero_siguiente:
    print(fila)
