print("\n")
print("#####################################################################################################")
print("\n")
print("     Algoritmo para pedir numeros n y determinar cunatos son pares e impares con su suma total ")
print("\n")
print("#####################################################################################################")
print("\n")

cantidad_numeros=int(input("Ingrese la cantidad de números que desea utilizar: "))
print("\n")


contador_Pares=0
contador_Impares=0

suma_Pares=0
suma_Impares=0
suma_numeros=0

vector_Pares=""
vector_Impares=""

vector_Posicion_Pares=""
vector_Posicion_Impares=""

for numeros in range(cantidad_numeros):

	numero=float(input(f"Ingrese el número {numeros+1}: "))

	#validacion para llevar el conteo de los números sena pares o impares
	if numero%2==0:

		contador_Pares+=1
		suma_Pares+=numero
		vector_Pares += f" {numero} - "
		vector_Posicion_Pares += f"  {numeros+1}"

	else:

		contador_Impares+=1
		suma_Impares+=numero
		vector_Impares += f" {numero} - "
		vector_Posicion_Impares += f"  {numeros+1}"


	#se trabaja con numeros flotantes para integra cualquiera y se incrementa en si mismo
	suma_numeros+=numero

print("\n")
print("###################################################################")
print("\n")
print("       Estadisticas de los datos númericos ingresados")
print("\n")
print("###################################################################")
print("\n")
print("Los numeros ingresados fueron: ",cantidad_numeros)
print("\n")
print("\n")
print("####################################################################")
print("\n")
print("                           números pares ")
print("\n")
print("De los números ingresados ",contador_Pares," fueron pares")
print("La suma de los números pares ingresados es: ",suma_Pares)
print("\n")
print("Los números pares ingresados fueron: ",vector_Pares)
print("y esos números fueron ingresados en las posciones del ciclo: ",vector_Posicion_Pares)
print("\n")
print("####################################################################")
print("\n")
print("\n")
print("####################################################################")
print("\n")
print("                           números impares ")
print("\n")
print("De los números ingresados ",contador_Impares," fueron impares")
print("La suma de los números pares ingresados es: ",suma_Impares)
print("\n")
print("Los números impares ingresados fueron: ",vector_Impares)
print("y esos números fueron ingresados en las posciones del ciclo: ",vector_Posicion_Impares)
print("\n")
print("La suma total de todos los números ingresados es: ",suma_numeros)
print("\n")
print("####################################################################")
print("\n")
