### Alumno: Nicolás Chaine
# 4) Dada una lista con valores repetidos:
# datos = [1, 3, 5, 3, 7, 1, 9, 5, 3]
# ● Crear una nueva lista sin elementos repetidos.
# ● Mostrar el resultado.

listaConRepetidos = [1, 3, 5, 3, 7, 1, 9, 5, 3]
listaSinRepetidos = []

#  con un for recorro cada numero de la lista. Si el numero no esta en la lista nueva, lo agrego, si no no hace nada y sigue iterando la lista con repetidos
for numero in listaConRepetidos:
    if numero not in listaSinRepetidos:
        listaSinRepetidos.append(numero)

print(f"Lista con repetidos: {listaConRepetidos}")
print(f"Lista sin repetidos: {listaSinRepetidos}")