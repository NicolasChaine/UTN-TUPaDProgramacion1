### Alumno: Nicolás Chaine
# 8) Crear una matriz con las notas de 5 estudiantes en 3 materias.
# ● Mostrar el promedio de cada estudiante.
# ● Mostrar el promedio de cada materia.

matrizEstudiantes = [[8,8,9], [10,6,9], [4,7,8], [7,6,9], [10,9,10]]
# Declaro todas las variables para las materias en 0, para luego utilizarlas para sacar el promedio
sumaNotasM1 = 0
sumaNotasM2 = 0
sumaNotasM3 = 0

for estudiante in range(5):
    # Sabiendo que tienen 3 notas fijas cada estudiante, calculo el promedio en la misma linea
    promedioEstudiante = (matrizEstudiantes[estudiante][0] + matrizEstudiantes[estudiante][1] + matrizEstudiantes[estudiante][2]) / 3
    print(f"El promedio del estudiante {estudiante + 1} es de {promedioEstudiante:.2f}.")

    sumaNotasM1 += matrizEstudiantes[estudiante][0]
    sumaNotasM2 += matrizEstudiantes[estudiante][1]
    sumaNotasM3 += matrizEstudiantes[estudiante][2]

promedioM1 = sumaNotasM1 / 5
promedioM2 = sumaNotasM2 / 5
promedioM3 = sumaNotasM3 / 5

print(f"\nEl promedio de notas de la primer materia es de {promedioM1:.2f}.")
print(f"El promedio de notas de la segunda materia es de {promedioM2:.2f}.")
print(f"El promedio de notas de la tercer materia es de {promedioM3:.2f}.")
