### Alumno: Nicolás Chaine
### Ejercicio 2 — “Acceso al Campus y Menú Seguro”

usuario = "alumno"
clave = "python123"
intentos = 3
cuentaBloqueada = 0
opcionSeleccionada = 0

for i in range (1, intentos + 1):
    usuarioIngresado = input(f"Intento {i}/3 - Usuario: ").strip()
    claveIngresada = input("Clave: ").strip()
    
    if(usuarioIngresado != usuario or claveIngresada != clave):
        print("Error: credenciales inválidas.")
        print("")

        if i == 3:
            print("Cuenta bloqueada.")
            cuentaBloqueada = 1
            break

        continue
    else:
        print("Acceso concedido.")
        print("")
        break
        
if cuentaBloqueada == 0:
    print("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
    while True:
        opcionSeleccionada = input("Opción: ").strip()

        if not (opcionSeleccionada.isdigit()):
            print("Error: ingrese un número válido.")
            continue

        opcionSeleccionada = int(opcionSeleccionada)
        if (opcionSeleccionada < 1 or opcionSeleccionada > 4):
            print("Error: opción fuera de rango.")
            continue

        match opcionSeleccionada: # No recuerdo si vimos esto, pero me parecio la forma mas limpia de escribirlo. Si no, se puede hacer con if-elif-else.
            case 1:
                print("Inscripto")
            case 2:
                nuevaClave = input("Nueva clave: ").strip()

                if len(nuevaClave) < 6:
                    print("Error: mínimo 6 caracteres.\n\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
                    continue

                confirmacionClave = input("Por favor, confirme su nueva clave: ").strip()

                if (nuevaClave != confirmacionClave):
                    print("Error. Las claves no son iguales.\n\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
                    continue
                else:
                    print("Clave modificada correctamente!\n\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
                    continue    

            case 3:
                print("'La vida es una lenteja: o la tomas o la dejas'")
            case 4:
                break
        
print("Muchas gracias por usar nuestra aplicación. Saludos!")