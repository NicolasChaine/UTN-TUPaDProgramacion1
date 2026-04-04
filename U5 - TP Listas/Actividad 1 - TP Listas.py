### Alumno: Nicolás Chaine
# 1) Crear una lista con las notas de 10 estudiantes.
# ● Mostrar la lista completa.
# ● Calcular y mostrar el promedio.
# ● Indicar la nota más alta y la más baja.

listaNotas = [5, 8, 3, 10, 4, 4, 6, 7, 10, 6]
print(f"Lista completa de notas: {listaNotas}")

sumaNotas = 0
maxNota = listaNotas[0]
minNota = listaNotas[0]

for nota in listaNotas:
    sumaNotas += nota

    if nota > maxNota:
        maxNota = nota
        
    if nota < minNota:
        minNota = nota

print(f"La nota mínima es: {minNota}")
print(f"La nota máxima es: {maxNota}")

promedioNotas = sumaNotas / len(listaNotas)
print(f"El promedio de las notas es: {promedioNotas}")