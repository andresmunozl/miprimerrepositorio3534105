import time
print("############################################################################################################")
print("\n")
print("    Ejercicio para realizar una cuenta regresiva  e imprimir en pantalla dependiendo si es par o impar")
print("\n")
print("############################################################################################################")
print("\n")

cantidad_Segundos=int(input("Ingrese la cantidad de segundos: "))

print("\n")

for cuenta in range(cantidad_Segundos,0,-1):

	# 3. Verificamos si el número actual es par o impar
    if cuenta % 2 == 0:
        print(f"{cuenta} *")
    else:
        print(cuenta)
    
    # 4. Pausamos el programa por 1 segundo antes de continuar con el siguiente número
    time.sleep(1)

print("\n")
# 5. Mensaje final al salir del ciclo (cuando llega a 0)
print("¡BOOM!")
