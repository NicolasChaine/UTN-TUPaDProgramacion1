### Alumno: Nicolás Chaine
# 7) Crear una matriz (lista anidada) de 7x2 con las temperaturas mínimas y máximas de
# una semana.
# ● Calcular el promedio de las mínimas y el de las máximas.
# ● Mostrar en qué día se registró la mayor amplitud térmica.

matrizTemperaturas = [[13,20], [14,24], [9,15], [8,14], [5,13], [10,14], [12, 20]]

listaMinimas = []
listaMaximas = []
sumaMinimas = 0
sumaMaximas = 0

# Con dos for anidados completo las listas de max y min
for dia in range(7):
    for temperatura in range(2):
        if temperatura == 0:
            listaMinimas.append(matrizTemperaturas[dia][temperatura])
        else:
            listaMaximas.append(matrizTemperaturas[dia][temperatura])

# Con otros 2 for acumulo los valores y luego los divido por el tamaño de la lista para sacar el promedio. Desp muestro los resultados
for tempMin in listaMinimas:
    sumaMinimas += tempMin
promedioMin = sumaMinimas / len(listaMinimas)

for tempMax in listaMaximas:
    sumaMaximas += tempMax
promedioMax = sumaMaximas / len(listaMinimas)

print(f"El promedio de temperaturas mínimas es de {promedioMin:.1f} grados.")
print(f"El promedio de temperaturas máximas es de {promedioMax:.1f} grados.")

# Con un nuevo for calculo la amplitud termica (maxima diferencia entre temp max y min de un dia)
# Primero guardo la info por si el resultado se encuentra en el subindice 0, luego sobreescribo (de ser necesario) y muestro los resultados
amplitudTermica = listaMaximas[0] - listaMinimas[0]
diaAmplitud = 0

for dia in range(7):
    amplitudTermicaParcial = listaMaximas[dia] - listaMinimas[dia]
    if amplitudTermicaParcial > amplitudTermica:
        amplitudTermica = amplitudTermicaParcial
        diaAmplitud = dia

print(f"La mayor amplitud termica se dio el dia N°{diaAmplitud + 1} en donde la temperatura minima fue de {listaMinimas[diaAmplitud]} grados y la maxima de {listaMaximas[diaAmplitud]} grados, dejando una diferencia de temperatura de {amplitudTermica} grados.")