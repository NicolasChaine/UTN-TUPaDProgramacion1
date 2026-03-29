### Alumno: Nicolás Chaine
### Ejercicio 4 — “Escape Room: La Bóveda”

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
contadorForzarCerradura = 0
bloqueo = False

nombreAgente = input("Nombre del agente: ").strip()
while not nombreAgente.isalpha():
    nombreAgente = input("El nombre no es válido. Probá nuevamente: ").strip()

print(f"""
Bienvenid@, agente {nombreAgente}.
Estas encerrad@ en una boveda y tenes que escapar.
Tenés {energia} puntos de energía y {tiempo} horas para abrir las 3 cerraduras.
Buena suerte!""")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueo:
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Oh no! Sucedió algo terrible.. La alarma esta sonando y el tiempo es muy poco... ¡¡LA PUERTA SE BLOQUEÓ!!\n\nJUEGO FINALIZADO\nResultado: DERROTA (por bloqueo)")
        break


    print(f"Estado actual: Energia: {energia}, Tiempo: {tiempo} horas, Cerraduras abiertas: {cerraduras_abiertas}, Alarma: {'ON' if alarma else 'OFF'}")
    opcionSeleccionada = input("""Selecciona una de las siguientes opciones:
    1) Forzar cerradura (costo: -20 energía, -2 horas)
    2) Hackear panel (costo: -10 energía, -3 horas)
    3) Descansar (costo: +15 energía (máx 100), -1 hora; si alarma ON: -10 energía extra)
    Opción: """).strip()

    if not (opcionSeleccionada.isdigit()):
        print("Error: ingrese una opcion válida.\n")
        continue

    opcionSeleccionada = int(opcionSeleccionada)
    if (opcionSeleccionada < 1 or opcionSeleccionada > 3):
        print("Error: opción fuera de rango.\n")
        continue

    print("------------------------------------------------------------") # solo para que se vea mas prolijo el output

    match opcionSeleccionada:
        case 1: # Forzar cerradura
            contadorForzarCerradura += 1
            energia -= 20
            tiempo -= 2

            if(alarma):
                print("La alarma está activada. No puedes forzar cerraduras. (Energía: -20 y Tiempo: -2 horas)\n")
                continue

            if contadorForzarCerradura >= 3:
                print("Oh no! Has forzado la cerradura 3 veces consecutivas y esto activó un mecanismo de seguridad que activó la alarma!\nLa cerradura SE TRABÓ y se ACTIVÓ la ALARMA (Energía: -20 y Tiempo: -2 horas)\n")
                alarma = True
                continue
                

            if(energia < 40):
                numeroRiesgoAlarma = input("Se consumio bastante energia y se activo un mecanismo de seguridad.\nVes un panel de seguridad donde debes ingresar un numero del 1 al 3.\nOjo! Uno de ellos activa la alarma...\nNumero elegido: ").strip()
                while numeroRiesgoAlarma != '1' and numeroRiesgoAlarma != '2' and numeroRiesgoAlarma != '3':
                    numeroRiesgoAlarma = input("Numero invalido. Ingrese un numero del 1 al 3. Ojo! Uno de ellos activa la alarma...:").strip()
                
                if numeroRiesgoAlarma == "3":
                    print("ALARMA ACTIVADA!!!\n\nLa cerradura NO SE ABRIÓ y se ACTIVÓ la ALARMA (Energía: -20 y Tiempo: -2 horas)\n")
                    alarma = True
                    continue
                else:                    
                    print("Has forzado una cerradura correctamente! (Energía: -20, Tiempo: -2 horas, Cerraduras abiertas: +1)\n")
                    cerraduras_abiertas += 1
                    continue
            else:
                print("Has forzado una cerradura correctamente! (Energía: -20, Tiempo: -2 horas, Cerraduras abiertas: +1)\n")
                cerraduras_abiertas += 1
                continue
        case 2: # Hackear panel
            contadorForzarCerradura = 0
            energia -= 10
            tiempo -= 3

            print("Tenes que hackear el panel en 4 pasos.\nIngrese UN SOLO CARACTER en cada paso.\nSi logras acumular un codigo bastante largo quizas puedas abrir una cerradura!")
            for i in range(4):                
                codigoIngresado = input(f"Paso {i+1}: ").strip()
                while not len(codigoIngresado) == 1:
                    codigoIngresado = input(f"Código inválido: recuerda que es UN SOLO CARACTER. Intenta nuevamente.\nPaso {i+1}: ").strip()
                
                codigo_parcial += codigoIngresado
                print(f"Código parcial: {codigo_parcial}")
            
            if len(codigo_parcial) >= 8:
                print("Has hackeado el panel correctamente y esto abrió una cerradura! (Energía: -10, Tiempo: -3 horas, Cerraduras abiertas: +1)\n")
                cerraduras_abiertas += 1
                continue
            else:
                print("No lograste abrir la cerradura pero quizas sea en la próxima... Sigue intentando! (Energía: -10 y Tiempo: -3 horas)\n")
                continue

        case 3: # Descansar
            contadorForzarCerradura = 0
            energia += 15
            if energia > 100:
                energia = 100
            tiempo -= 1

            if alarma:
                energia -= 10
                print("Has descansado pero la alarma está activada, lo que te hizo perder energía extra... (Energía: +15 (-10 por alarma) y Tiempo: -1 hora)\n")
                continue
            else:
                print("Has descansado y recuperaste algo de energía! (Energía: +15 y Tiempo: -1 hora)\n")
                continue

if cerraduras_abiertas == 3:
    print("¡Felicidades! Has abierto las 3 cerraduras y escapaste de la bóveda!\n\nJUEGO FINALIZADO\nResultado: VICTORIA")
elif energia <= 0:
    print("Oh no! Te quedaste sin energía y no puedes seguir intentando...\n\nJUEGO FINALIZADO\nResultado: DERROTA (sin energía)")
elif tiempo <= 0:
    print("Oh no! Se acabó el tiempo y no lograste abrir las 3 cerraduras...\n\nJUEGO FINALIZADO\nResultado: DERROTA (sin tiempo)")