### Alumno: Nicolás Chaine
### Ejercicio 5 — “Escape Room:"La Arena del Gladiador"

print("--- BIENVENIDO A LA ARENA ---")

nombreGladiador = input("Nombre del Gladiador: ").strip()
while not nombreGladiador.isalpha():
    nombreGladiador = input("Error: Solo se permiten letras.\nNombre del Gladiador: ").strip()

print(f"=== INICIO DEL COMBATE ===")

vidaGladiador = 100
vidaEnemigo = 100
pocionesDeVida = 3
dañoAtaquePesado = 15
dañoEnemigo = 12
turnoGladiador = True

while vidaGladiador > 0 and vidaEnemigo > 0:
    print(f"{nombreGladiador} (HP: {vidaGladiador}) vs Enemigo (HP: {vidaEnemigo}) | Pociones: {pocionesDeVida}")

    opcionSeleccionada = input("""Elige accion:
    1) Ataque Pesado
    2) Ráfaga Veloz
    3) Curar
    Opción: """).strip()

    while not (opcionSeleccionada.isdigit()) or not (int(opcionSeleccionada) >= 1 and int(opcionSeleccionada) <= 3): #antes la validacion la hacia con ifs (como en los ejercicios anteriores) pero con este while puedo lograr que la salida sea exactamente igual al ejemplo de ejecucion en consola que dicta la consigna.   
        opcionSeleccionada = input("Error: ingrese un numero valido.\nOpción: ").strip()

    opcionSeleccionada = int(opcionSeleccionada)
    match opcionSeleccionada:
        case 1: # Ataque pesado
            print(">> ¡Inicias un ataque pesado!")
            if (vidaEnemigo < 20):
                dañoAtaquePesado = dañoAtaquePesado * 1.5
                vidaEnemigo -= dañoAtaquePesado
                print(f">¡Daño crítico! Atacaste al enemigo por {dañoAtaquePesado} puntos de daño!") 
                continue ## Siempre que se realice este ataque el enemigo ya moriria, asi que no tiene sentido que el enemigo contraataque despues de esto.

            vidaEnemigo -= dañoAtaquePesado
            print(f">¡Atacaste al enemigo por {dañoAtaquePesado} puntos de daño!")

            vidaGladiador -= dañoEnemigo
            print(">> ¡El enemigo te atacó por 12 puntos de daño!")
            print("=== NUEVO TURNO ===")
            continue

        case 2: # Ráfaga Veloz
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vidaEnemigo -= 5
                print(f">Golpe conectado por 5 de daño")

            vidaGladiador -= dañoEnemigo
            print(">> ¡El enemigo contraataca por 12 puntos!")
            print("=== NUEVO TURNO ===")
            continue

        case 3: # Curar
            if pocionesDeVida > 0:
                vidaGladiador += 30
                pocionesDeVida -= 1
                print(f">> ¡Usaste una poción de vida y recuperaste 30 puntos de salud!")
            else:
                print(f">>¡No quedan pociones!")

            vidaGladiador -= dañoEnemigo
            print(">> ¡El enemigo te atacó por 12 puntos de daño!")
            print("=== NUEVO TURNO ===")
            continue

if vidaGladiador > 0:
    print(f"¡VICTORIA! {nombreGladiador} ha ganado la batalla.")
else:
    print(f"DERROTA. Has caido en combate.")