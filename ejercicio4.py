#ejercicio 4 "escape room: la boveda"

#variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_cerradura_contador = 0

#ingresar nombre del agente
nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():
    nombre = input("Por favor ingrese un nombre valido: ")

#ver opciones del menu
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
    opcion = input("""
1. Forzar cerradura
2. Hackear panel
3. Descansar
Opcion elegida: """)
    while not opcion.isdigit():
        opcion = input("""Por favor ingrese una opcion valida de las siguientes:
1. Forzar cerradura
2. Hackear panel
3. Descansar
""")
    match opcion:
        case '1':

            #forzar cerradura

            forzar_cerradura_contador += 1
            energia -= 20
            tiempo -= 2

            #si el jugador forza cerradura 3 veces se activa la alarma

            if forzar_cerradura_contador == 3:
                alarma = True
            elif energia < 40:
                num_riesgo = input("Elegi un numero del 1 al 3: ")
                while not num_riesgo.isdigit():
                    num_riesgo = input("Por favor ingresa un numero del 1 al 3")
                if num_riesgo == '3':
                    alarma = True
            if not alarma:
                cerraduras_abiertas += 1
                print(f"Has abierto una cerradura. ({cerraduras_abiertas})")
        case '2':

            #hackear panel

            forzar_cerradura_contador = 0
            energia -= 10
            tiempo -= 3
            for i in range(4):
                letra = input("Ingrese una letra: ")
                codigo_parcial += letra
                print(codigo_parcial)
            if len(codigo_parcial) >= 8:
                cerraduras_abiertas += 1
        case '3':

#descansar

            forzar_cerradura_contador = 0
            energia += 15
            tiempo -= 1
            if energia > 100:
                energia = 100
            if alarma:
                energia -= 10
            print(f"Energia luego de descansar: {energia}")
            print(f"Tiempo luego de descansar: {tiempo}")
        case _:
            print("Error: ingresó una opcion invalida.") 

#condiciones de fin

if alarma:
    print("DERROTA (BLOQUEO)")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA")
elif cerraduras_abiertas == 3:
    print("VICTORIA")
