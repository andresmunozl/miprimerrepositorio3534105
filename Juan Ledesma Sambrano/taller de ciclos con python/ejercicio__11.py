
import time

# Variables principales
cantidad_pomodoros = int(input("¿Cuantos Pomodoros desea realizar?: "))

tiempo_trabajo = 0
tiempo_descanso = 0

print("\n")
print("############################################################")
print("#                                                          #")
print("#                SIMULADOR DE POMODORO                     #")
print("#                                                          #")
print("############################################################")

print("\n                  INICIANDO SESION")
print("------------------------------------------------------------")
print(f"Pomodoros programados: {cantidad_pomodoros}")
print("Tiempo de trabajo: 25 segundos")
print("Tiempo de descanso: 5 segundos")
print("------------------------------------------------------------")

# Ciclo principal para controlar los Pomodoros
for pomodoro in range(cantidad_pomodoros):

    print(f"\nPOMODORO {pomodoro + 1}")
    print("------------------------------------------------------------")
    print("\n          TIEMPO DE TRABAJO")

    # Simular los 25 segundos de trabajo
    for segundo in range(25):

        print(f"Trabajando... {segundo + 1}/25 segundos")
        time.sleep(1)
        tiempo_trabajo += 1

    print("\n¡TIEMPO DE TRABAJO COMPLETADO!")
    print("Preparando descanso...")

    # Simular los 5 segundos de descanso
    for segundo in range(5):

        print(f"Descansando... {segundo + 1}/5 segundos")
        time.sleep(1)
        tiempo_descanso += 1

    print("\n¡DESCANSO FINALIZADO!")
    print("------------------------------------------------------------")

# Mostrar resumen de la sesión
print("\n")
print("############################################################")
print("#                                                          #")
print("#                 SESION FINALIZADA                        #")
print("#                                                          #")
print("############################################################")

print("\n                 RESUMEN DE ACTIVIDAD")
print("------------------------------------------------------------")
print(f"Pomodoros completados:  {cantidad_pomodoros}")
print(f"Tiempo de trabajo:      {tiempo_trabajo} segundos")
print(f"Tiempo de descanso:     {tiempo_descanso} segundos")
print(f"Tiempo total:           {tiempo_trabajo + tiempo_descanso} segundos")
print("------------------------------------------------------------")

print("\n             ¡BUEN TRABAJO!")
print("############################################################")
