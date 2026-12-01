import time

print("########################################################")
print("              CARRERA DE CARACOLES")
print("########################################################\n")

# Inicialización de variables
posicion_a = 0
posicion_b = 0
meta = 20

recta_final_a = False
recta_final_b = False

turno = 0

# Desarrollo de la carrera
while posicion_a < meta and posicion_b < meta:

    turno += 1

    print(f"\n--------------- TURNO {turno} ---------------")

    # Movimiento del caracol A
    velocidad_a = int(input("Ingrese el avance del Caracol A: "))
    posicion_a += velocidad_a

    print(f"Posición del Caracol A: {posicion_a}")

    # Verificar entrada a la recta final del caracol A
    if posicion_a > 10 and not recta_final_a:
        print("¡Caracol A: Entrando a la recta final!")
        recta_final_a = True
        time.sleep(1)

    # Verificar si el caracol A ganó
    if posicion_a >= meta:
        print("\n¡EL CARACOL A HA GANADO LA CARRERA!")
        break

    # Movimiento del caracol B
    velocidad_b = int(input("Ingrese el avance del Caracol B: "))
    posicion_b += velocidad_b

    print(f"Posición del Caracol B: {posicion_b}")

    # Verificar entrada a la recta final del caracol B
    if posicion_b > 10 and not recta_final_b:
        print("¡Caracol B: Entrando a la recta final!")
        recta_final_b = True
        time.sleep(1)

    # Verificar si el caracol B ganó
    if posicion_b >= meta:
        print("\n¡EL CARACOL B HA GANADO LA CARRERA!")
        break

# Resultados finales
print("\n########################################################")
print("                 RESULTADOS DE LA CARRERA")
print("########################################################")
print(f"Caracol A: {posicion_a}/{meta}")
print(f"Caracol B: {posicion_b}/{meta}")
print(f"Turnos realizados: {turno}")
print("########################################################")