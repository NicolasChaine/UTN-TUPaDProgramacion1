### Alumno: Nicolás Chaine
# 2) Pedir al usuario que cargue 5 productos en una lista.
# ● Mostrar la lista ordenada alfabéticamente. Investigue el uso del método sorted().
# ● Preguntar al usuario qué producto desea eliminar y actualizar la lista.


listaProductos = []
print("A continuacion se le pedira que ingrese el nombre de 5 productos.\n")

# En este for cargo los productos
for producto in range(5):
    listaProductos.append(input(f"Por favor, ingrese el producto {producto + 1}: "))

# Aca ordeno la lista
listaProductosOrdenada = sorted(listaProductos)
print(f"La lista ordenada es la siguiente: {listaProductosOrdenada}")

productoAEliminar = input("Ingrese el nombre del producto que desea eliminar: ")
# Hago una bandera para saber si la lista sufre modificaciones (eliminacion) o no
banderaEliminacion = False

if productoAEliminar in listaProductosOrdenada:
    listaProductosOrdenada.remove(productoAEliminar)
    banderaEliminacion = True

if banderaEliminacion:
    print(f"La lista quedo de la siguiente manera: {listaProductosOrdenada}")
else:
    print(f"El producto ingresado no se encontraba en la lista y la misma no sufrio modificaciones: \nLa lista quedo de la siguiente manera: {listaProductosOrdenada}")
