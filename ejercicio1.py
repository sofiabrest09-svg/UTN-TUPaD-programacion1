#ejercicio 1 "caja del kiosco"
total_descuento = 0
total = 0
ahorro = 0
promedio = 0
#pedir nombre del cliente

while True:
    nombre = input("ingrese el nombre del cliente: ")
    if nombre.isalpha() :
        break
    else:
        print ("error en el ingreso de nombre. Ingrese solo letras")

#pedir cantidad de productos
cantidad_productos = input("ingrese la cantidad de productos a compar: ")
while cantidad_productos.isdigit()== False or int(cantidad_productos) == 0:
    cantidad_productos = input("error. ingrese un numero mayor a 0: ")

cantidad_productos = int(cantidad_productos)

#por cada producto, pedir precio, pedir si tiene descuento y usar for

for i in range (cantidad_productos):
    precio = input(f"producto {i+1} - precio: ")
    while precio.isdigit() == False:
        precio = input("por favor ingrese un numero entero: ")

    precio = int(precio)

    total += precio

    tiene_descuento = input("El producto tiene descuento? (S/N) (ingresar s si tiene descuento, ingresar n si no tiene descuento""): ").upper()
    if  tiene_descuento == 'S':
        total_descuento += precio * 0.9
        ahorro += precio * 0.1
    else:
        total_descuento += precio

promedio = total_descuento / cantidad_productos

#al final mostramos los resultados con y sin descuento

print(f"cliente: {nombre}")
print(f"cantidad de productos: {cantidad_productos}")
print(f"""Total sin descuentos: ${total}
Total con descuentos: ${total_descuento}
Ahorro: ${ahorro}
Promedio por producto: ${promedio:.2f}""")