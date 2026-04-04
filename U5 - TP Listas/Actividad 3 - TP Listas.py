### Alumno: Nicolás Chaine
# 3) Generar una lista con 15 números enteros al azar entre 1 y 100.
# ● Crear una lista con los pares y otra con los impares.
# ● Mostrar cuántos números tiene cada lista.

import random

listaNumerosAzar = []
listaPares = []
listaImpares = []

for i in range(15):
    # La funcion random.randint(1, 100) la vi con la IA porque no sabia bien como generar los numeros al azar.
    # Genero el numero al azar.
    numeroAzar = random.randint(1, 100)
    
    # Guardo todo en una lista general
    listaNumerosAzar.append(numeroAzar)

    # Miro si es par o impar y lo guardo en listas apartes
    if numeroAzar % 2 == 0:
        listaPares.append(numeroAzar)
    else:
        listaImpares.append(numeroAzar)

print(f"Los 15 numeros al azar generados son los siguientes:\n{listaNumerosAzar}\n")
print(f"La lista de pares tiene {len(listaPares)} numeros y son los siguientes:\n{sorted(listaPares)}\n")
print(f"La lista de impares tiene {len(listaImpares)} numeros y son los siguientes:\n{sorted(listaImpares)}")