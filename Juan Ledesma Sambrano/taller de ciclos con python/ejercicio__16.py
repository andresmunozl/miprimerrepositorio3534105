import time

print("########################################################")
print("                 SIMULADOR DE RELOJ")
print("########################################################\n")

# Solicitar hora inicial
horas = int(input("Ingrese la hora inicial (0-23): "))
minutos = int(input("Ingrese los minutos iniciales (0-59): "))
segundos = int(input("Ingrese los segundos iniciales (0-59): "))

print("\n########################################################")
print("                RELOJ EN FUNCIONAMIENTO")
print("########################################################\n")

# Ejecutar el reloj durante 60 segundos
for iteracion in range(60):

    print(f"{horas:02d}:{minutos:02d}:{segundos:02d}")

    time.sleep(1)

    segundos += 1

    # Controlar el cambio de minuto
    if segundos == 60:
        segundos = 0
        minutos += 1

        # Controlar el cambio de hora
        if minutos == 60:
            minutos = 0
            horas += 1

            # Reiniciar el reloj después de las 23 horas
            if horas == 24:
                horas = 0

print("\n########################################################")
print("                 RELOJ DETENIDO")
print("########################################################")