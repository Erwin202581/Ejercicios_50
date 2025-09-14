# Mi primera función

def despedir(nombre):
    """Esta función despide a una persona por su nombre"""
    mensaje = f"Adiós {nombre}, ¡que tengas un excelente día!"
    return mensaje  # Devuelve el mensaje de despedida


# Usar la función (llamarla)
despedida1 = despedir("Lucía")
despedida2 = despedir("Julián")
despedida3 = despedir("Camila")

print("Usando mi función de despedida:")
print(despedida1)
print(despedida2)
print(despedida3)

# También podemos usarla directamente
print("\nUsando directamente:")
print(despedir("Mateo"))
print(despedir("Valentina"))
