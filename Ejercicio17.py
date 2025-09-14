# Lista de compras inteligente

compras = ["pan", "leche", "huevos"]
print("Lista inicial:")

# Después de agregar queso y yogur:

compras.append("queso")
compras.append("yogur")
print(compras)

# Después de insertar mantequilla en posición 1:
compras.insert(1, "mantequilla")
print(compras)


# Después de eliminar huevos:
compras.remove("huevos")
print(compras)

# Eliminar el primer elemento pan
compras.pop(0)
print(compras)
