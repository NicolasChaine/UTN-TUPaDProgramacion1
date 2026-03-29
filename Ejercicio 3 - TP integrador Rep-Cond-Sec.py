### Alumno: Nicolás Chaine
### Ejercicio 3 (Alta) — “Agenda de Turnos con nombres (sin listas)”

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""
turnosOcupadosLunes = 0
turnosDisponiblesLunes = 4
turnosOcupadosMartes = 0
turnosDisponiblesMartes = 3

nombreOperador = input("Nombre del operador: ").strip()
while not nombreOperador.isalpha():
    nombreOperador = input("El nombre no es válido. Probá nuevamente: ").strip()

while True:
    print(f"""
Bienvenid@ {nombreOperador}, por favor seleccione una opción:
1) Reservar turno
2) Cancelar turno
3) Ver agenda del dia
4) Ver resumen general
5) Cerrar sistema
          """)
    opcionSeleccionada = input("Opción: ").strip()
    if not (opcionSeleccionada.isdigit()):
        print("Error: ingrese una opcion válida.")
        continue

    opcionSeleccionada = int(opcionSeleccionada)
    if (opcionSeleccionada < 1 or opcionSeleccionada > 5):
        print("Error: opción fuera de rango.")
        continue

    match opcionSeleccionada:
        case 1:
            while True:
                diaSeleccionado = input("Por favor, seleccione un día (1 = Lunes / 2 = Martes): ").strip()
                while diaSeleccionado != '1' and diaSeleccionado != '2':
                    diaSeleccionado = input("Día no válido. Probá nuevamente (1 = Lunes / 2 = Martes): ").strip()
                
                nombrePaciente = input("Nombre del paciente: ").strip()
                while not nombrePaciente.isalpha():
                    nombrePaciente = input("El nombre no es válido. Probá nuevamente: ").strip()
                
                if diaSeleccionado == '1':
                    if nombrePaciente == lunes1 or nombrePaciente == lunes2 or nombrePaciente == lunes3 or nombrePaciente == lunes4:
                        print("Error: el paciente ya tiene un turno reservado para el lunes.")                    
                    elif lunes1 == "":
                        lunes1 = nombrePaciente
                        print(f"Turno reservado para {nombrePaciente} el Lunes en el 1er turno.")
                        turnosOcupadosLunes += 1
                        turnosDisponiblesLunes -= 1
                    elif lunes2 == "":
                        lunes2 = nombrePaciente
                        print(f"Turno reservado para {nombrePaciente} el Lunes en el 2er turno.")
                        turnosOcupadosLunes += 1
                        turnosDisponiblesLunes -= 1
                    elif lunes3 == "":
                        lunes3 = nombrePaciente
                        print(f"Turno reservado para {nombrePaciente} el Lunes en el 3er turno.")
                        turnosOcupadosLunes += 1
                        turnosDisponiblesLunes -= 1
                    elif lunes4 == "":
                        lunes4 = nombrePaciente
                        print(f"Turno reservado para {nombrePaciente} el Lunes en el 4to turno.")
                        turnosOcupadosLunes += 1
                        turnosDisponiblesLunes -= 1
                    else:
                        print("Lo sentimos, no hay turnos disponibles para el Lunes.")
                elif diaSeleccionado == '2':
                    if nombrePaciente == martes1 or nombrePaciente == martes2 or nombrePaciente == martes3:
                        print("Error: el paciente ya tiene un turno reservado para el martes.")                    
                    elif martes1 == "":
                        martes1 = nombrePaciente
                        print(f"Turno reservado para {nombrePaciente} el Martes en el 1er turno.")
                        turnosOcupadosMartes += 1
                        turnosDisponiblesMartes -= 1
                    elif martes2 == "":
                        martes2 = nombrePaciente
                        print(f"Turno reservado para {nombrePaciente} el Martes en el 2do turno.")
                        turnosOcupadosMartes += 1
                        turnosDisponiblesMartes -= 1
                    elif martes3 == "":
                        martes3 = nombrePaciente
                        print(f"Turno reservado para {nombrePaciente} el Martes en el 3er turno.")
                        turnosOcupadosMartes += 1
                        turnosDisponiblesMartes -= 1
                    else:
                        print("Lo sentimos, no hay turnos disponibles para el Martes.")
                
                
                opcionSeleccionada = input("1 = Volver al menú principal, 2 = Reservar otro turno): ").strip()
                while not (opcionSeleccionada.isdigit() and (int(opcionSeleccionada) == 1 or int(opcionSeleccionada) == 2)):
                    opcionSeleccionada = input("Error: ingrese una opcion válida. 1 = Volver al menú principal, 2 = Reservar otro turno): ").strip()
                    continue

                if(int(opcionSeleccionada) == 1):
                    break
                else:
                    continue

        case 2:
            while True:
                diaSeleccionado = input("Por favor, seleccione un día (1 = Lunes / 2 = Martes): ").strip()
                while diaSeleccionado != '1' and diaSeleccionado != '2':
                    diaSeleccionado = input("Día no válido. Probá nuevamente (1 = Lunes / 2 = Martes): ").strip()
                
                nombrePaciente = input("Nombre del paciente: ").strip()
                while not nombrePaciente.isalpha():
                    nombrePaciente = input("El nombre no es válido. Probá nuevamente: ").strip()
                
                if diaSeleccionado == '1':
                    if nombrePaciente == lunes1:
                        lunes1 = ""
                        print(f"Turno cancelado para {nombrePaciente} el Lunes en el 1er turno.")
                        turnosOcupadosLunes -= 1
                        turnosDisponiblesLunes += 1
                    elif nombrePaciente == lunes2:
                        lunes2 = ""
                        print(f"Turno cancelado para {nombrePaciente} el Lunes en el 2do turno.")
                        turnosOcupadosLunes -= 1
                        turnosDisponiblesLunes += 1
                    elif nombrePaciente == lunes3:
                        lunes3 = ""
                        print(f"Turno cancelado para {nombrePaciente} el Lunes en el 3er turno.")
                        turnosOcupadosLunes -= 1
                        turnosDisponiblesLunes += 1
                    elif nombrePaciente == lunes4:
                        lunes4 = ""
                        print(f"Turno cancelado para {nombrePaciente} el Lunes en el 4to turno.")
                        turnosOcupadosLunes -= 1
                        turnosDisponiblesLunes += 1
                    else:
                        print("Error: no se encontró un turno reservado para ese paciente el Lunes.")
                elif diaSeleccionado == '2':
                    if nombrePaciente == martes1:
                        martes1 = ""
                        print(f"Turno cancelado para {nombrePaciente} el Martes en el 1er turno.")
                        turnosOcupadosMartes -= 1
                        turnosDisponiblesMartes += 1
                    elif nombrePaciente == martes2:
                        martes2 = ""
                        print(f"Turno cancelado para {nombrePaciente} el Martes en el 2do turno.")
                        turnosOcupadosMartes -= 1
                        turnosDisponiblesMartes += 1
                    elif nombrePaciente == martes3:
                        martes3 = ""
                        print(f"Turno cancelado para {nombrePaciente} el Martes en el 3er turno.")
                        turnosOcupadosMartes -= 1
                        turnosDisponiblesMartes += 1
                    else:
                        print("Error: no se encontró un turno reservado para ese paciente el Martes.")
                
                opcionSeleccionada = input("1 = Volver al menú principal, 2 = Cancelar otro turno): ").strip()
                while not (opcionSeleccionada.isdigit() and (int(opcionSeleccionada) == 1 or int(opcionSeleccionada) == 2)):
                    opcionSeleccionada = input("Error: ingrese una opcion válida. 1 = Volver al menú principal, 2 = Cancelar otro turno): ").strip()
                    continue

                if(int(opcionSeleccionada) == 1):
                    break
                else:
                    continue
        case 3:
            while True:
                diaSeleccionado = input("Por favor, seleccione un día (1 = Lunes / 2 = Martes): ").strip()

                while diaSeleccionado != '1' and diaSeleccionado != '2':
                    diaSeleccionado = input("Día no válido. Probá nuevamente (1 = Lunes / 2 = Martes): ").strip()
                
                if diaSeleccionado == '1':
                    print(f"""Agenda del Lunes:
1er turno: {lunes1 if lunes1 != "" else "(libre)"}
2do turno: {lunes2 if lunes2 != "" else "(libre)"}
3er turno: {lunes3 if lunes3 != "" else "(libre)"}
4to turno: {lunes4 if lunes4 != "" else "(libre)"}""")
                elif diaSeleccionado == '2':
                    print(f"""Agenda del Martes:
1er turno: {martes1 if martes1 != "" else "(libre)"}
2do turno: {martes2 if martes2 != "" else "(libre)"}
3er turno: {martes3 if martes3 != "" else "(libre)"}""")
                
                opcionSeleccionada = input("1 = Volver al menú principal, 2 = Volver a ver la agenda del dia): ").strip()
                while not (opcionSeleccionada.isdigit() and (int(opcionSeleccionada) == 1 or int(opcionSeleccionada) == 2)):
                    opcionSeleccionada = input("Error: ingrese una opcion válida. 1 = Volver al menú principal, 2 = Volver a ver la agenda del dia): ").strip()
                    continue

                if(int(opcionSeleccionada) == 1):
                    break
                else:
                    continue
        case 4:
            if turnosOcupadosLunes > turnosOcupadosMartes:
                diaConMasTurnos = "Lunes"
            elif turnosOcupadosMartes > turnosOcupadosLunes:
                diaConMasTurnos = "Martes"
            else:
                diaConMasTurnos = "Empate"

            print(f"""Resumen general:
 * Turnos ocupados Lunes: {turnosOcupadosLunes}
 * Turnos disponibles Lunes: {turnosDisponiblesLunes}
 * Turnos ocupados Martes: {turnosOcupadosMartes}
 * Turnos disponibles Martes: {turnosDisponiblesMartes}
 * Dia con mas turnos: {diaConMasTurnos}
            """)

            opcionSeleccionada = input("1 = Volver al menú principal: ").strip()
            while not (opcionSeleccionada.isdigit() and (int(opcionSeleccionada) == 1)):
                opcionSeleccionada = input("Error: ingrese una opcion válida. 1 = Volver al menú principal: ").strip()
                continue

            if(int(opcionSeleccionada) == 1):
                continue
        case 5:
            break

print("Muchas gracias por usar nuestro sistema. Saludos!")