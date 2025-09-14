# Simulación básica de animal que se mueve y pierde energía

import random


class Animal:
    def __init__(self, nombre, tipo, energia=100):
        self.nombre = nombre
        self.tipo = tipo
        self.energia = energia
        self.vivo = True

    def mover(self):
        if self.vivo:
            self.energia -= 5
            if self.energia <= 0:
                self.vivo = False
                print(f"{self.nombre} murió por falta de energía.")
            else:
                print(f"{self.nombre} se movió. Energía restante: {self.energia}")


animal = Animal("Tigre", "carnívoro")
for _ in range(22):
    animal.mover()
