### Alumno: Nicolás Chaine
# 9) Representar un tablero de Ta-Te-Ti como una lista de listas (3x3).
# ● Inicializarlo con guiones "-" representando casillas vacías.
# ● Permitir que dos jugadores ingresen posiciones (fila, columna) para colocar "X" o "O".
# ● Mostrar el tablero después de cada jugada.

# Creo y muestro la matriz
matrizTATETI = [["-","-","-"],["-","-","-"],["-","-","-"]]
print(f"\nBienvenido al TA-TE-TI.\nLa partida esta a punto de comenzar. A continuación podrá ver el tablero:\n")

# Seteo el ganador como falso. Mientras el ganador sea falso, se seguira ejecutando el bucle
# Tambien pongo cruz como false para poder indicar si va cruz o circulo
cruz = False

while True:
    for i in range(3):
        print(matrizTATETI[i])

    # Estas son las validaciones con todas las combinaciones para saber quien con gano (o si empataron). Con la ia vi que se puede hacer un for y otra forma para simplificarlo mucho pero prefiero dejar esto que es lo que me salio naturalmente.
    if matrizTATETI[0] == ["X","X","X"] or matrizTATETI[1] == ["X","X","X"] or matrizTATETI[2] == ["X","X","X"] or (matrizTATETI[0][0] == "X" and matrizTATETI[1][1] == "X" and matrizTATETI[2][2] == "X") or (matrizTATETI[2][0] == "X" and matrizTATETI[1][1] == "X" and matrizTATETI[0][2] == "X") or (matrizTATETI[0][0] == "X" and matrizTATETI[0][1] == "X" and matrizTATETI[0][2] == "X") or (matrizTATETI[1][0] == "X" and matrizTATETI[1][1] == "X" and matrizTATETI[1][2] == "X") or (matrizTATETI[2][0] == "X" and matrizTATETI[2][1] == "X" and matrizTATETI[2][2] == "X"):
        print("\n¡¡¡¡¡¡Ganaron las X !!!!!!")
        break
    elif matrizTATETI[0] == ["O","O","O"] or matrizTATETI[1] == ["O","O","O"] or matrizTATETI[2] == ["O","O","O"] or (matrizTATETI[0][0] == "O" and matrizTATETI[1][1] == "O" and matrizTATETI[2][2] == "O") or (matrizTATETI[2][0] == "O" and matrizTATETI[1][1] == "O" and matrizTATETI[0][2] == "O") or (matrizTATETI[0][0] == "O" and matrizTATETI[0][1] == "O" and matrizTATETI[0][2] == "O") or (matrizTATETI[1][0] == "O" and matrizTATETI[1][1] == "O" and matrizTATETI[1][2] == "O") or (matrizTATETI[2][0] == "O" and matrizTATETI[2][1] == "O" and matrizTATETI[2][2] == "O"):
        print("\n¡¡¡¡¡¡Ganaron los CIRCULOS !!!!!!")
        break

    #Reviso fila por fila para ver si hay espacios vacios. Si los hay, se pasa a true la bandera y sigue el juego. Si no hay espacio y sigue como falso, hay un brak y termina
    hayEspacio = False
    for fila in matrizTATETI:
        if "-" in fila:
            hayEspacio = True
    
    if hayEspacio == False:
        print("\nEl juego es un empate!!!")
        break


    # Indica si va cruz o circulo
    if cruz:
        print("\nLe toca a las X!\n")
    else:
        print("\nLe toca a los CIRCULOS!\n")

    #Aca hago una validacion por si la posicion que seleccionan ya estaba ocupada con anterioridad:
    while True:
        # Input con validacion para ingresar 1, 2 o 3 con el valor de fila
        filaSeleccionada = input("Ingrese la fila en la que quiere jugar (1, 2 o 3): ")    
        while not (filaSeleccionada.isdigit()) or filaSeleccionada not in ["1","2","3"]:   
            filaSeleccionada = input("Error: ingrese un numero valido.\nIngrese la fila en la que quiere jugar (1, 2 o 3): ").strip()
        filaSeleccionada = int(filaSeleccionada)

        # Input con validacion para ingresar 1, 2 o 3 con el valor de columna
        columnaSeleccionada = input("Ingrese la columna en la que quiere jugar (1, 2 o 3): ")
        while not (columnaSeleccionada.isdigit()) or columnaSeleccionada not in ["1","2","3"]:   
            columnaSeleccionada = input("Error: ingrese un numero valido.\nIngrese la columna en la que quiere jugar (1, 2 o 3): ").strip()
        columnaSeleccionada = int(columnaSeleccionada)

        if matrizTATETI[filaSeleccionada - 1][columnaSeleccionada - 1] == "X":
            print("\nEn esta posición ya hay una CRUZ! Juga de nuevo.\n")
            continue     
        elif matrizTATETI[filaSeleccionada - 1][columnaSeleccionada - 1] == "O":
            print("\nEn esta posición ya hay un CIRCULO! Juga de nuevo.\n")        
            continue
        #salgo
        break


    print("---------------------------------")

    # Aca pongo las X o los O segun lo seleccionado. A los parametros de las matrices les resto 1 para que quede correcto el subindice que arranca desde 0. 
    if cruz:
        matrizTATETI[filaSeleccionada - 1][columnaSeleccionada - 1] = "X"
    else:
        matrizTATETI[filaSeleccionada - 1][columnaSeleccionada - 1] = "O"

    # Aca le cambio el valor a cruz para decir a quien le toca
    if not cruz:
        cruz = True
    else:
        cruz = False
    
    # Aca vuelvo para arriba con el continue2
    print(f"\nExcelente jugada! Elegiste la fila {filaSeleccionada} y la columna {columnaSeleccionada}.\nEl tablero actualizado se ve asi:\n")
    continue

# Este ejercicio fue genial :D