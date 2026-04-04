### Alumno: Nicolás Chaine
# 10) Una tienda registra las ventas de 4 productos durante 7 días, en una matriz de 4x7.
# ● Mostrar el total vendido por cada producto.
# ● Mostrar el día con mayores ventas totales.
# ● Indicar cuál fue el producto más vendido en la semana.

matrizProductos = [[5,12,13,10,5,7,20], [1,8,6,11,9,10,9], [1,0,2,1,1,2,5], [8,2,5,2,10,6,14]]
listaVentasPorDia = [0,0,0,0,0,0,0]

productoMasVendido = 0
totalProductoMasVendido = 0

# For para recorrer la matriz y ver cada producto. Las unidades las guardo en unidadesVendidas y luego lo vuelvo a setear en 0 en cada vuelta del for, para que guarde la suma en esa variable de nuevo.
for producto in range(len(matrizProductos)):
    unidadesVendidas = 0

    # For para recorrer cada producto y sumar los numeros en su interior. 
    for ventas in range(len(matrizProductos[producto])):
        unidadesVendidas += matrizProductos[producto][ventas]

        # Hice una lista donde guardo 7 valores en 0 (siete dias) y mientras recorre los dias de ventas de cada producto, guardo en esa lista el total de ventas por dia de todos los productos.
        listaVentasPorDia[ventas] += matrizProductos[producto][ventas]


    # Chequeo cual es el producto mas vendido con la info del bucle anterior
    if unidadesVendidas >= totalProductoMasVendido:
        productoMasVendido = producto + 1
        totalProductoMasVendido = unidadesVendidas

    print(f"El producto N°{producto + 1} vendió {unidadesVendidas} unidades en los 7 dias")

# Aca creo la estructura para mostrar el dia con mas ventas
totalMaxProductos = 0
diaMaxProductos = 0

for i in range(len(listaVentasPorDia)):    
    if listaVentasPorDia[i] >= totalMaxProductos:
        diaMaxProductos = i+1
        totalMaxProductos = listaVentasPorDia[i]

print(f"\nEl dia con mas ventas de la semana fue el dia N°{diaMaxProductos} con un total de {totalMaxProductos} unidades vendidas entre los cuatro productos.")
print(f"El producto mas vendido fue el producto N°{productoMasVendido} con un total de {totalProductoMasVendido} unidades vendidas.\n")