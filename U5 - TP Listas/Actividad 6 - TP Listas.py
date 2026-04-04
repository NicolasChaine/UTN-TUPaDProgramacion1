### Alumno: Nicolás Chaine
# 6) Dada una lista con 7 números, rotar todos los elementos una posición hacia la derecha
# (el último pasa a ser el primero).

import random

listaNumeros = []
listaNumerosSinElUltimo = []
listaNumerosRotada = []

for i in range(7):
    # Mando 7 nums al azar del 1 al 20
    listaNumeros.append(random.randint(1,20)) 

print(f"Lista actual: {listaNumeros}")

# me guardo el ultimo numero
backupUltimoNumero = listaNumeros[-1]

# Hago una nueva lista sin el ultimo numero
for i in range(6):
    listaNumerosSinElUltimo.append(listaNumeros[i])

# Guardo el ultimo en una lista nueva
listaNumerosRotada.append(backupUltimoNumero)

#Concateno las listas para establecer nuevo orden
listaNumerosRotada = listaNumerosRotada + listaNumerosSinElUltimo

print(f"Lista rotada: {listaNumerosRotada}")