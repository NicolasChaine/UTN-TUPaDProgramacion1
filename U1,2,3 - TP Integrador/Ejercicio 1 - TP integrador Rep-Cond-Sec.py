### Alumno: Nicolás Chaine
### Ejercicio 1— “Caja del Kiosco”

nombreCliente = input("Cliente: ").strip()
while not (nombreCliente.isalpha()): 
    nombreCliente = input("El nombre no es válido. Probá nuevamente: ").strip()

cantidadProductos = input("Cantidad de productos: ").strip()
while not (cantidadProductos.isdigit() and int(cantidadProductos) > 0):
    cantidadProductos = input("La cantidad no es válida. Probá nuevamente: ").strip()

cantidadProductos = int(cantidadProductos)

totalSinDescuento = 0
totalConDescuento = 0

for i in range(1, cantidadProductos + 1):
    precioProducto = input(f"Producto {i} - Precio: ").strip()

    while not precioProducto.isdigit():
        precioProducto = input(f"Error: el precio ingresado no es válido. Probá nuevamente: ").strip()

    precioProducto = int(precioProducto)
    totalSinDescuento += precioProducto

    descuento = input(f"Producto {i} - Descuento (S/N): ").strip().lower()

    while not (descuento == 's' or descuento == 'n'):
        descuento = input(f"Error: la opción ingresada no es válida. Probá nuevamente (S/N): ").strip().lower()

    if descuento == 's':
        precioConDescuento = precioProducto * 0.9  # aplico 10% de descuento
    else:
        precioConDescuento = precioProducto

    totalConDescuento += precioConDescuento
    print(f"Producto {i} - Precio: ${precioProducto} Descuento (S/N): {descuento}\n") # A esto me refiero en el comentario final


ahorroTotal = totalSinDescuento - totalConDescuento
promedioPorProducto = totalConDescuento / cantidadProductos

print(f"\nTotal sin descuentos: ${totalSinDescuento}")
print(f"Total con descuentos: ${totalConDescuento:.2f}")
print(f"Ahorro: ${ahorroTotal:.2f}")
print(f"Promedio por producto: ${promedioPorProducto:.2f}")

## La unica forma que se me ocurrio para lograr la salida esperada sugerida en la consigna (mostrando todos los productos juntos con precio y descuento) fue con una lista, y todavia no vimos eso.