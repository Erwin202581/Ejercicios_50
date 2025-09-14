# Clasificador de las notas

nota = float(input("Ingresa la nota: "))
if nota >= 90:
    clasificacion = "Excelente"
    print("Eres un Excelente estudiante 👍")
elif nota >= 70:
    clasificacion = "Buena"
    print("Eres un buen estudiante ✔️")
else:
    clasificacion = "Debes mejorar"
    print("Tienes bajo rendimiento, debes esforzarte y cumplir con tus metas ")
print(f"Tu nota es {nota}")
print(f"Calificación {clasificacion}")