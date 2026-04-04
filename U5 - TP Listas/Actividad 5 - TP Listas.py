### Alumno: Nicolás Chaine
# 5) Crear una lista con los nombres de 8 estudiantes presentes en clase.
# ● Preguntar al usuario si quiere agregar un nuevo estudiante o eliminar uno existente.
# ● Mostrar la lista final actualizada.

listaEstudiantes = ["Alan", "Matias", "Alma", "Sabrina", "Juan", "Laura", "Ana", "Lucas"]

print(f"La lista actual de los estudiantes en clase es la siguiente:\n{listaEstudiantes}\n")

# Aca pregunto si quiere agregar a alguien o no con las validaciones. Si aprieta 2 (no) saltea hasta la otra seccion
opcionSeleccionada = input("Deseas agregar un estudiante nuevo? Presione 1 (si) o 2 (no):")

while not (opcionSeleccionada.isdigit()) or not (int(opcionSeleccionada) >= 1 and int(opcionSeleccionada) <= 2):   
    opcionSeleccionada = input("Error: ingrese un numero valido.\nDeseas agregar un estudiante nuevo? Presione 1 (si) o 2 (no):").strip()

opcionSeleccionada = int(opcionSeleccionada)

if opcionSeleccionada == 1:
    estudianteParaAgregar = input("Ingrese el nombre del estudiante que desea agregar: ")
    listaEstudiantes.append(estudianteParaAgregar)
    print(f"Has agregado a {estudianteParaAgregar} con exito!")

print(f"\nLa lista actual de los estudiantes en clase es la siguiente:\n{listaEstudiantes}\n")

# Aca pregunto si quiere eliminar a alguien o no. Si aprieta 2 (no) saltea hasta donde se muestran los prints
opcionSeleccionada = input("Deseas eliminar un estudiante ya existente? Presione 1 (si) o 2 (no):")

while not (opcionSeleccionada.isdigit()) or not (int(opcionSeleccionada) >= 1 and int(opcionSeleccionada) <= 2):   
    opcionSeleccionada = input("Error: ingrese un numero valido.\nDeseas eliminar un estudiante ya existente? Presione 1 (si) o 2 (no):").strip()

opcionSeleccionada = int(opcionSeleccionada)

if opcionSeleccionada == 1:
    estudianteParaEliminar = input("Ingrese el nombre del estudiante que desea eliminar: ")
    if estudianteParaEliminar in listaEstudiantes:
        listaEstudiantes.remove(estudianteParaEliminar)
        print(f"Has eliminado a {estudianteParaEliminar} de la lista con exito!")
    else:
        print(f"Error. No se ha encontrado a {estudianteParaEliminar} en la lista para eliminar")


print(f"\nLa lista final de los estudiantes en clase quedo de la siguiente manera:\n{listaEstudiantes}\n")