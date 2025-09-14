# Simulador de ecosistema

import random


class Criatura:
    def __init__(self, nombre, especie, energia=100, x=0, y=0):
        self.nombre = nombre
        self.especie = especie  # "herbívoro", "carnívoro", etc.
        self.energia = energia
        self.x = x
        self.y = y
        self.activa = True

    def desplazarse(self):
        """Desplaza a la criatura en una dirección aleatoria y reduce su energía."""
        if self.activa:
            dx = random.randint(-1, 1)
            dy = random.randint(-1, 1)
            self.x += dx
            self.y += dy
            self.energia -= 5

            print(
                f"{self.nombre} se mueve a ({self.x}, {self.y}). Energía restante: {self.energia}")

            if self.energia <= 0:
                self.activa = False
                print(
                    f"{self.nombre} se ha quedado sin energía y ya no puede moverse.")

    def mostrar_estado(self):
        estado = "activa" if self.activa else "inactiva"
        print(
            f"{self.nombre} [{self.especie}] | Posición: ({self.x}, {self.y}) | Energía: {self.energia} | Estado: {estado}")


# Crear una pequeña "reserva" de criaturas
ecosistema = [
    Criatura("Tobi", "herbívoro"),
    Criatura("Nina", "carnívoro"),
    Criatura("Leo", "omnívoro", energia=80),
]

print("SIMULACIÓN DE CRIATURAS EN MOVIMIENTO")
print("=" * 40)

# Simular varios turnos
for turno in range(1, 6):
    print(f"\nTurno {turno}")
    for criatura in ecosistema:
        criatura.desplazarse()

# Mostrar estados finales
print("\nESTADO FINAL DE LAS CRIATURAS")
print("=" * 40)
for criatura in ecosistema:
    criatura.mostrar_estado()
