### Alumno: Nicolás Chaine
# 12) Pedir al usuario que ingrese 8 números enteros y almacenarlos en una lista.
# ● Mostrar la lista original.
# ● Mostrar la lista ordenada de menor a mayor.
# ● Mostrar la lista ordenada de mayor a menor.
# ● Investigar el uso de sorted() y del parámetro reverse.

print("Bienvenido. Tenes que ingresar 8 numeros enteros para avanzar.")
listaNumeros = []

for i in range(8):
    numeroIngresado = input(f"Ingrese el N°{i+1}: ").strip() 

    # Esta validacion la hice con ayuda de la IA, para asegurar que se puedan ingresar numeros negativos
    # Mira si es un numero valido y que, de empezar con un - por ser negativo, que sea un numero valido de la posicion [1] en adelante.
    while not (numeroIngresado.isdigit() or (numeroIngresado.startswith("-") and numeroIngresado[1:].isdigit())):
        numeroIngresado = input(f"Error: ingrese un numero valido.\nIngrese el N°{i+1}: ").strip()

    # Tengo que castear los numeros con el int al ingresarlos si no despues no se ordenan bien
    listaNumeros.append(int(numeroIngresado))

print(f"La lista generada es la siguiente: {listaNumeros}")
# Sorted: ordena de menor a mayor. Viene con el reverse como false por defecto
print(f"La lista ordenada de menor a mayor es la siguiente: {sorted(listaNumeros)}")
# Con el reverse=True le ordenamos que sea de mayor a menor
print(f"La lista ordenada de mayor a menor es la siguiente: {sorted(listaNumeros, reverse=True)}")
