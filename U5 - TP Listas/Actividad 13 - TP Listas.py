### Alumno: Nicolás Chaine
# 13) Dada la siguiente lista de puntajes de un videojuego:
# puntajes = [450, 1200, 875, 990, 300, 1500, 640]
# ● Mostrar el puntaje más alto y el más bajo.
# ● Mostrar la lista ordenada de mayor a menor (ranking).
# ● Indicar en qué posición del ranking se encuentra el puntaje 990.

# Armo al lista normal y las ordenadas (de menos a mayor y viceversa)
listaPuntajes = [450, 1200, 875, 990, 300, 1500, 640]
listaOrdenadaCreciente = sorted(listaPuntajes)
listaOrdenadaDecreciente = sorted(listaPuntajes, reverse=True)

print(f"El puntaje mas bajo es de {listaOrdenadaCreciente[0]} puntos y el mas alto es de {listaOrdenadaCreciente[-1]} puntos.\n")

# Con un for armo el ranking y me guardo la posicion del 990 que pregunta la consigna
print("El ranking es el siguiente: ")
for i in range(len(listaPuntajes)):
    print(f"Puesto N°{i + 1}: {listaOrdenadaDecreciente[i]}")
    if listaOrdenadaDecreciente[i] == 990:
        posicion990 = i + 1

print(f"\nComo se puede ver, el puntaje 990 se encuentra en la posicion N°{posicion990} del ranking.\n")
