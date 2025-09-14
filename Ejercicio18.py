# Calculadora de calificaciones


calificaciones = [7.5, 8.2, 7.8, 6.5, 6.9, 6.8, 8.1, 6.5]

print("Calificaciones del estudiante:")
print(calificaciones)
# Estadísticas básicas
tmaterias = len(calificaciones)
snotas = sum(calificaciones)  # sum() suma todos los elementos
promedio = snotas / tmaterias
nota_mayor = max(calificaciones)  # max() encuentra el mayor
nota_menor = min(calificaciones)  # min() encuentra el menor
print(f"\n--- ESTADÍSTICAS ---")
print(f"Total de materias: {tmaterias}")
print(f"Suma de todas las notas: {snotas}")
print(f"Promedio: {promedio:.2f}")  # :.2f redondea a 2 decimales
print(f"Nota más alta: {nota_mayor}")
print(f"Nota más baja: {nota_menor}")
# Contar notas aprobadas (>=7.0)
aprobadas = 0
for nota in calificaciones:  # for recorre cada elemento
    if nota >= 7.0:
        aprobadas += 1
print(f"Materias aprobadas: {aprobadas} de {tmaterias}")
