lista_nombres=list()

for indice in range(6):
	nombre=input(f"Ingrese el nombre {indice+1}: ")
	lista_nombres.append(nombre)

print("\n\nLista de nombres con el ingreso igual: ")
print(*lista_nombres,sep=",  ")
print("\n\nLista de nombres al reves:")
for valor in range(5,-1,-1):
	print(lista_nombres[valor],end=" ")