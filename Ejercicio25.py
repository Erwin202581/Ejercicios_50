# Sistema de registro de estudiantes

alumnos = []  # Lista global para almacenar alumnos


def registrar_alumno(nombre, edad, curso):
    """Agrega un nuevo alumno al sistema"""
    alumno = {
        "nombre": nombre,
        "edad": edad,
        "curso": curso,
        "notas": []
    }
    alumnos.append(alumno)
    print(f" Alumno {nombre} registrado correctamente.")


def buscar_alumno(nombre):
    """Busca un alumno por nombre y devuelve su índice"""
    for idx, alumno in enumerate(alumnos):
        if alumno["nombre"].lower() == nombre.lower():
            return idx
    return -1


def añadir_nota(nombre, asignatura, nota):
    """Añade una nota a un alumno especificado"""
    indice = buscar_alumno(nombre)
    if indice != -1:
        nota_dict = {"asignatura": asignatura, "nota": nota}
        alumnos[indice]["notas"].append(nota_dict)
        print(f" Nota agregada para {nombre}: {asignatura} = {nota}")
    else:
        print(f" No se encontró el alumno {nombre}")


def promedio_alumno(nombre):
    """Calcula el promedio de notas de un alumno"""
    indice = buscar_alumno(nombre)
    if indice != -1:
        notas = alumnos[indice]["notas"]
        if notas:
            suma = sum(n["nota"] for n in notas)
            promedio = suma / len(notas)
            return round(promedio, 2)
        else:
            return 0
    else:
        return None


def mostrar_informe():
    """Imprime un informe con todos los alumnos y sus datos"""
    print("\n" + "=" * 50)
    print("INFORME DE ALUMNOS")
    print("=" * 50)
    for alumno in alumnos:
        print(f"\nNombre: {alumno['nombre']}")
        print(f"Edad: {alumno['edad']} años")
        print(f"Curso: {alumno['curso']}")
        if alumno["notas"]:
            print("Notas:")
            for nota in alumno["notas"]:
                print(f" - {nota['asignatura']}: {nota['nota']}")
            promedio = promedio_alumno(alumno['nombre'])
            print(f"Promedio general: {promedio}")
        else:
            print("No hay notas registradas")
        print("-" * 30)


# Probando el sistema
print("SISTEMA DE GESTIÓN DE ALUMNOS")

registrar_alumno("Laura Méndez", 17, "11 grado")
registrar_alumno("Diego Fernández", 16, "10 grado")
registrar_alumno("Sofía Torres", 15, "9 grado")

añadir_nota("Laura Méndez", "Matemáticas", 9.7)
añadir_nota("Laura Méndez", "Literatura", 8.5)
añadir_nota("Diego Fernández", "Ciencias", 7.9)
añadir_nota("Diego Fernández", "Matemáticas", 6.8)
añadir_nota("Sofía Torres", "Historia", 8.9)
añadir_nota("Pedro Gómez", "Matemáticas", 7.0)  # Alumno no registrado

mostrar_informe()
