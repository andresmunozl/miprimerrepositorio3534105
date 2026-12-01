lista_numero=list()
suma_total=0

for indice in range(5):
	numero=float(input(f"Ingrese el número {indice+1}: "))
	lista_numero.append(numero)
	suma_total+=numero

promedio=suma_total/5
print("\n")

"""
for posicion in lista_numero:
	print(posicion)
"""
print("Los números de la lista son:\n")
print(*lista_numero,sep=",  ")
print("\n\nLa sumata total de esos números es: ",suma_total)
print("El promedio de la lista de números es: ",promedio,"\n")
	
	