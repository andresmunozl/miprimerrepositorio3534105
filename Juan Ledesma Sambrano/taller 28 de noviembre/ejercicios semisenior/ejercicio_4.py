lista_numeros=list()
print("\n")

for indice in range(8):
	numero=float(input(f"Ingrese el número {indice+1}: "))
	lista_numeros.append(numero)

mayor=lista_numeros[0]
menor=lista_numeros[0]

posicion_mayor=0
posicion_menor=0

for numero in lista_numeros:

	if numero>mayor:
		mayor=numero
		posicion_mayor=lista_numeros.index(numero)

	if menor>numero:
		menor=numero
		posicion_menor=lista_numeros.index(numero)

print("\n\nEl número mayor es: ",mayor)
print("Esta en la poiscion: ",posicion_mayor+1)
print("\nEl número manor es: ",menor)
print("Esta en la poiscion: ",posicion_menor+1,"\n")

