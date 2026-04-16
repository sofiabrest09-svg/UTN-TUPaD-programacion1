#ejercicio 2 "acceso al campus y menu seguro"

# definir credenciales fijas
#usuario correcto
credencial_usuario = "alumno"
#clave correcta
credencial_contraseña = "python123"
#nuevo usuario
usuario = ""
#nueva contraseña
contraseña = ""
acceso = False
contador = 0
opcion = ''
#permitir solo 3 intentos
while not acceso and contador < 3:
    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")

    if usuario == credencial_usuario and contraseña == credencial_contraseña:
        print("Acceso concedido.")
        acceso = True
    else:
        print("Error: credenciales invalidas.")
        contador += 1
        #si falla 3 veces, bloquear la cuenta
if contador == 3:
    print("Cuenta bloqueada.")
#si ingresa bien, mostrar menu repetitivo
if acceso:
    print("1) Estado    2) Cambiar clave    3) Mensaje    4) Salir")
    #validacion del menu
    while opcion != '4':
        opcion = input("Opción: ")
        if not opcion.isdigit():
            print("Error: ingrese un numero valido.")
        else:
            #mostrar inscripto
            match opcion:
                case '1':
                    print("Estado: Inscripto")
                    #cambiar contraseña
                case '2':
                    nueva_contraseña = input("Nueva clave: ")
                    if len(nueva_contraseña) < 6:
                        print("Error: mínimo 6 caracteres.")
                    else:
                        confirmar_contraseña = input("Ingrese nuevamente la contraseña: ")
                        if nueva_contraseña == confirmar_contraseña:
                            credencial_contraseña = nueva_contraseña
                            print("La contraseña se ha actualizado")
                        else: 
                            print("Las contraseñas no coinciden.")
                            #mostrar mensaje motivacional
                case '3':
                    print("Un pequeño paso hoy es un gran paso para mañana. No hace falta ir perfecto, solo seguir avanzando.")
                    #salir del menu
                case '4':
                    pass
                case _:
                    print("Error: opcion fuera de rango.")
