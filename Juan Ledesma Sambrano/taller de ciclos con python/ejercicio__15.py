import time

print("########################################################")
print("              SISTEMA DE CONTROL DE AFORO")
print("########################################################\n")

# Inicialización de variables
capacidad_maxima = 50
personas_adentro = 0

# Control de entradas y salidas
while True:

    movimiento = input("Ingrese la cantidad de personas que entran o salen (+/-), o CERRAR para finalizar: ")

    # Finalizar el sistema
    if movimiento.upper() == "CERRAR" or movimiento == "0":
        break

    cantidad_personas = int(movimiento)

    print("\n--------------------------------------------------------")

    # Validar el ingreso de personas
    if cantidad_personas > 0:

        if personas_adentro + cantidad_personas > capacidad_maxima:
            print("ERROR: Se supera la capacidad máxima del salón.")
            print("Entrada denegada. Intente nuevamente.")

            time.sleep(1)

        else:
            personas_adentro += cantidad_personas
            print(f"Ingreso autorizado: {cantidad_personas} personas.")

    # Registrar la salida de personas
    elif cantidad_personas < 0:

        if personas_adentro + cantidad_personas < 0:
            print("ERROR: No pueden salir más personas de las que hay dentro.")

        else:
            personas_adentro += cantidad_personas
            print(f"Salida registrada: {abs(cantidad_personas)} personas.")

    # Mostrar estado actual del salón
    print(f"\nPersonas actualmente en el salón: {personas_adentro}")
    print(f"Espacios disponibles: {capacidad_maxima - personas_adentro}")
    print("--------------------------------------------------------\n")

# Resumen final
print("\n########################################################")
print("                 CONTROL DE AFORO CERRADO")
print("########################################################")
print(f"Personas que permanecen en el salón: {personas_adentro}")
print(f"Espacios disponibles: {capacidad_maxima - personas_adentro}")
print("########################################################")