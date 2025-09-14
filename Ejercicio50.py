# Simulador de Votaciones Inteligente

import random
from collections import Counter


def generar_votos(candidatos, total_votantes):
    """Genera votos aleatorios entre los candidatos"""
    votos = []
    for _ in range(total_votantes):
        voto = random.choice(candidatos)
        votos.append(voto)
    return votos


def contar_votos(votos):
    """Cuenta cuántos votos recibió cada candidato"""
    conteo = Counter(votos)
    return dict(conteo)


def mostrar_resultados(conteo):
    """Muestra los resultados en formato amigable"""
    total = sum(conteo.values())
    print("\nRESULTADOS DE LA VOTACIÓN")
    print("=" * 30)
    for candidato, cantidad in conteo.items():
        porcentaje = (cantidad / total) * 100
        barra = '█' * int(porcentaje // 2)
        print(f"{candidato:>10}: {cantidad} votos ({porcentaje:.1f}%) {barra}")
    print(f"\nTotal de votos: {total}")


def determinar_ganador(conteo):
    """Determina el ganador o si hay empate"""
    max_votos = max(conteo.values())
    ganadores = [candidato for candidato,
                 votos in conteo.items() if votos == max_votos]

    if len(ganadores) == 1:
        print(f"\nGanador: {ganadores[0]} con {max_votos} votos")
    else:
        print("\n¡Empate entre los siguientes candidatos!")
        for ganador in ganadores:
            print(f" - {ganador} con {max_votos} votos")


# === Simulación ===
candidatos = ["Ana", "Luis", "Sofía", "Carlos"]
votantes = 100

# Generar, contar y mostrar
votos = generar_votos(candidatos, votantes)
conteo = contar_votos(votos)
mostrar_resultados(conteo)
determinar_ganador(conteo)
