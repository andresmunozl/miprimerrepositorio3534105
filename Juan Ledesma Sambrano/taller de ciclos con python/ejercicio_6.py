
import time

# Variables principales
ciclos = int(input("Ingrese la cantidad de ciclos del semaforo: "))

tiempo_total = 0

print("\n")
print("############################################################")
print("#                                                          #")
print("#                  SIMULADOR DE SEMAFORO                   #")
print("#                                                          #")
print("############################################################")

print("\n                 INICIANDO SIMULACION\n")


# Ciclo para controlar las repeticiones del semáforo
for ciclo in range(ciclos):

    print("------------------------------------------------------------\n")
    print(f"                          CICLO {ciclo + 1}")
    

    # Luz roja: 3 segundos
    print("\n          ROJO")
    print("Detenerse...")
    time.sleep(3)
    tiempo_total += 3

    # Luz amarilla: 1 segundo
    print("\n          AMARILLO")
    print("Precaucion...")
    time.sleep(1)
    tiempo_total += 1

    # Luz verde: 3 segundos
    print("\n          VERDE")
    print("Avanzar...")
    time.sleep(3)
    tiempo_total += 3

    print("\n")
    print("------------------------------------------------------------")
    print("\n")


"""
                        DATO CURIOSO DE ESTE EJERCICIO

la cantidad de segundos se puede calcular usando el acumulador dentro del for 
o simplemente el ejercicio por error nos da un total de 7 segundo en total entre los tres colores
asi que podemos multiplicar esa cantidad por el número de ciclos que ingrese el usuaario"""


# Mostrar resumen de la simulación
print("\n")
print("############################################################")
print("#                                                          #")
print("#                SIMULACION FINALIZADA                     #")
print("#                                                          #")
print("############################################################")

print("\n                 RESUMEN DE SIMULACION")
print("------------------------------------------------------------")
print(f"Ciclos realizados:       {ciclos}")
print(f"Tiempo total:            {tiempo_total} segundos")
print("------------------------------------------------------------")

print("\n############################################################")
