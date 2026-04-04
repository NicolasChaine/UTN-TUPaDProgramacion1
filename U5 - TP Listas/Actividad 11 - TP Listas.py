### Alumno: Nicolás Chaine
# 11) Crear una lista con los nombres de 10 estudiantes.
# ● Solicitar al usuario que ingrese un nombre a buscar.
# ● Indicar si el nombre se encuentra en la lista.
# ● Mostrar la posición en la que aparece.
# ● Si no se encuentra, informar que no está en la lista.

listaEstudiantes = ["Alan", "Matias", "Alma", "Sabrina", "Juan", "Laura", "Ana", "Lucas", "Martin", "Josefina"]

nombreIngresado = input("Por favor, ingrese el nombre que desea buscar: ")
    
# Primero busco si el nombre esta en la lista. Despues la recorro y me fijo si el nombre está (para guardarme el indice)
if nombreIngresado in listaEstudiantes:
    for i in range(len(listaEstudiantes)):
        if listaEstudiantes[i] == nombreIngresado:
            posicionNombre = i            
            # Salgo cuando encuentro el nombre
            break
    print(f"El nombre ingresado se encuentra en la lista en la posicion N°{posicionNombre + 1} (indice {posicionNombre} en la lista).")
else:
    print("Disculpa, el nombre no esta en la lista (capaz no pusiste las mayusculas correctamente).")