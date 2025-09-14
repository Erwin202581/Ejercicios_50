# Juego de la vida de Conway

import random
import time


def generar_matriz(filas, columnas, probabilidad_vida=0.3):
    """Crea una matriz con células vivas (1) y muertas (0)"""
    matriz = []
    for _ in range(filas):
        fila = [1 if random.random(
        ) < probabilidad_vida else 0 for _ in range(columnas)]
        matriz.append(fila)
    return matriz


def contar_adyacentes_vivos(matriz, f, c):
    """Cuenta células vivas alrededor de una celda"""
    vecinos = 0
    direcciones = [(-1, -1), (-1, 0), (-1, 1), (0, -1),
                   (0, 1), (1, -1), (1, 0), (1, 1)]
    for df, dc in direcciones:
        nf, nc = f + df, c + dc
        if 0 <= nf < len(matriz) and 0 <= nc < len(matriz[0]):
            vecinos += matriz[nf][nc]
    return vecinos


def siguiente_generacion(actual):
    """Aplica las reglas de evolución a cada celda"""
    filas = len(actual)
    columnas = len(actual[0])
    nueva = [[0]*columnas for _ in range(filas)]
    eventos = []

    for f in range(filas):
        for c in range(columnas):
            vivos = contar_adyacentes_vivos(actual, f, c)
            estado_actual = actual[f][c]

            if estado_actual == 1:
                if vivos < 2:
                    nueva[f][c] = 0
                    eventos.append((f, c, "muere por soledad"))
                elif vivos > 3:
                    nueva[f][c] = 0
                    eventos.append((f, c, "muere por sobrepoblación"))
                else:
                    nueva[f][c] = 1
            else:
                if vivos == 3:
                    nueva[f][c] = 1
                    eventos.append((f, c, "nace"))
    return nueva, eventos


def imprimir_matriz(matriz, generacion):
    """Muestra el estado actual del sistema"""
    print(f"\nGeneración {generacion}")
    for fila in matriz:
        linea = ''.join(['█' if celula else ' ' for celula in fila])
        print(linea)


def ejecutar_simulacion(filas=10, columnas=20, generaciones=10, velocidad=0.5):
    """Inicia la simulación del sistema"""
    estado = generar_matriz(filas, columnas)
    for gen in range(generaciones):
        imprimir_matriz(estado, gen)
        estado, eventos = siguiente_generacion(estado)
        if eventos:
            print(f" Cambios: {len(eventos)}")
            for f, c, evento in eventos[:5]:  # Mostrar solo los primeros 5
                print(f"  - ({f},{c}): {evento}")
        else:
            print(" Sin cambios")
        time.sleep(velocidad)


# -------------------
# INICIO DE LA SIMULACIÓN
# -------------------
print("JUEGO DE VIDA CELULAR")
print("=" * 30)
ejecutar_simulacion(filas=12, columnas=30, generaciones=15, velocidad=0.4)
