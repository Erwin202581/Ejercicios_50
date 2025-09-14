# Juego de la Vida - Contar vecinos vivos

def contar_vecinos_vivos(tablero, fila, columna):
    filas = len(tablero)
    columnas = len(tablero[0])
    vecinos_vivos = 0
    direcciones = [(-1, -1), (-1, 0), (-1, 1), (0, -1),
                   (0, 1), (1, -1), (1, 0), (1, 1)]

    for df, dc in direcciones:
        nf, nc = fila + df, columna + dc
        if 0 <= nf < filas and 0 <= nc < columnas:
            vecinos_vivos += tablero[nf][nc]
    return vecinos_vivos


tablero = [
    [0, 1, 0],
    [1, 1, 0],
    [0, 0, 1]
]
# Vecinos vivos alrededor del centro
print(contar_vecinos_vivos(tablero, 1, 1))
    