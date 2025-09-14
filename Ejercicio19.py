# Buscador en lista
frutas = ["manzana", "banana", "naranja", "kiwi", "uva", "banana", "pera"]
print("Lista de frutas:", frutas)

# Buscar si un elemento existe
fruta_buscada = "banana"
if fruta_buscada in frutas:
    print(f"\n{fruta_buscada} está en la lista")

    # Encontrar la primera posición
    posicion = frutas.index(fruta_buscada)
    print(f"Primera aparición en posición: {posicion}")

    # Contar cuántas veces aparece
    cantidad = frutas.count(fruta_buscada)
    print(f"Aparece {cantidad} veces en total")
else:
    print(f"\n{fruta_buscada} no está en la lista")

# Buscar múltiples frutas
buscadas = ["banana", "sandía", "kiwi"]
print(f"\nBuscando: {buscadas}")
for fruta in buscadas:
    if fruta in frutas:
        posicion = frutas.index(fruta)
        print(f"{fruta} encontrada en posición {posicion}")
    else:
        print(f"{fruta} no encontrada")
