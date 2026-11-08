import time

print("########################################################")
print("          SIMULADOR DE SENSOR DE TEMPERATURA")
print("########################################################\n")

# Inicialización de variables
alertas = 0

# Simulación de 10 lecturas del sensor
for iteracion in range(10):

    temperatura = float(input(f"Ingrese la temperatura actual (°C) - Lectura {iteracion + 1}: "))

    print("\n--------------------------------------------------------")

    if 20 <= temperatura <= 40:
        print(f"Temperatura: {temperatura} °C")
        print("ESTADO: Temperatura en rango normal.")

    elif temperatura > 40:
        alertas += 1

        print(f"Temperatura: {temperatura} °C")
        print(f"ALERTA DE SOBRECALENTAMIENTO N.º {alertas}")
        print("Activando proceso de enfriamiento...")

        time.sleep(2)

        if alertas > 3:
            print("\nSISTEMA APAGADO POR EMERGENCIA")
            break

    else:
        print(f"Temperatura: {temperatura} °C")
        print("ESTADO: Temperatura por debajo del rango normal.")

    print("--------------------------------------------------------\n")

# Resumen de la simulación
print("\n################## RESUMEN ##################")
print(f"Total de alertas registradas: {alertas}")

if alertas > 3:
    print("Estado final: SISTEMA APAGADO")
else:
    print("Estado final: SIMULACIÓN FINALIZADA")

print("#############################################")