
import time

pin_Secreto = 1234

saldo_Inicial = 50000

transaciones_Retiros = 0
transaciones_consignacion = 0

dinero_Retiros=0
dinero_Consignacion=0


print("#####################################################################")
print("\n")
print("            Programa para hacer retiros de un cajero")
print("\n")
print("#####################################################################")
print("\n")

for validacion in range(3):

    contrasena = int(input("Ingrese su pin de retiro: "))
    print("\n")

    if contrasena == pin_Secreto:

        print("PIN correcto. Bienvenido al cajero.")
        
        break

    elif validacion == 2:

        print("Lo sentimos, ha superado el número máximo de intentos.")

    else:

        print("PIN incorrecto, ingrese nuevamente.")
        print("\n")

else:

    # Se ejecuta cuando se agotan los intentos sin acertar el PIN.
    print("No puede acceder al cajero.")

    exit()


while True:

    print("##############################################################")
    print("\n")
    print("            Opciones de transacción")
    print("\n")
    print("1. Retirar")
    print("2. Consignar")
    print("3. Salir")
    print("\n")
    print("##############################################################")

    print("\n")

    opcion = int(input("Ingrese la opción que desea realizar: "))
    print("\n")

    if opcion == 1:

        cantidad_retiro = float(input("¿Cuánto dinero desea retirar?: "))
        print("\n")

        if cantidad_retiro <= 0:

            print("Ingrese una cantidad válida.")

        elif cantidad_retiro > saldo_Inicial:

            print("No tiene saldo suficiente para realizar este retiro.")

        else:

            
            saldo_Inicial -= cantidad_retiro
            dinero_Retiros+=cantidad_retiro
            transaciones_Retiros += 1

            print("Procesando su transacción...")
            time.sleep(2)
            print("Retiro realizado correctamente.")
            time.sleep(2)
            print("\n")
            print("El saldo actual de la cuenta es: ",saldo_Inicial)
            print("\n")

    elif opcion == 2:

        consignacion = float(input("Ingrese la cantidad que desea consignar: "))
        print("\n")

        if consignacion <= 0:

            print("Ingrese una cantidad válida.")

        else:

            saldo_Inicial += consignacion
            dinero_Consignacion+=consignacion
            transaciones_consignacion += 1

            print("Procesando su consignación...")
            time.sleep(2)
            print("Consignación realizada correctamente.")
            time.sleep(2)
            print("\n")
            print("El saldo actual de la cuenta es: ",saldo_Inicial)
            print("\n")

    elif opcion == 3:

        print("Gracias por utilizar nuestro cajero.")
        print("\n")
        break

    else:

        print("Opción no válida. Intente nuevamente.")
        print("\n")

print("\n")
print("#######################################################################")
print("\n")
print("                 DETALLES DE LAS TRANSACIONES REALIZADAS")
print("\n")
print("Transacciones de consignacion realizadas: ",transaciones_consignacion)
print("Transacciones de retiro realizadas: ",transaciones_Retiros)
print("\n")
print("Transacciones totales realizadas:", transaciones_Retiros+transaciones_consignacion)
print("\n\n")
print("                 VALORES DE LAS TRANSACIONES REALIZADAS")
print("\n")
print("El dinero total consignado fue de $",dinero_Consignacion)
print("El dinero total retirado fue de $",dinero_Retiros)
print("\n")
print("#######################################################################")



