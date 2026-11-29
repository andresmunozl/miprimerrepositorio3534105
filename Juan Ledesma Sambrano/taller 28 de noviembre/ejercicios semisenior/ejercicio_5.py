lista_numeros=list()

lista_nueva=list()

cantidad_numeros=int(input("\nCuantos números desea ingresar a una lista: "))

print("\n")
for indice in range(cantidad_numeros):

	numero=float(input(f"Ingrese el número {indice+1}: "))
	lista_numeros.append(numero)


#con ese ciclo creamos una lista nueva sin datos repetidos
#en ves de usar mas ciclo para recorrer la lista nueva solo validamos en cada posicion si el dato ingresar
#no esta dentro del grupo de datos de la lista nueva es decir y la posicion es 0 solo busca en un solo indice
#pero si la posicion aumenta a 1 ya busca en dos indices de la lista nueva y asi sucesivamente
for dato in lista_numeros:
	 if dato not in lista_nueva:
	 	lista_nueva.append(dato)


#en vez de usar mas lineas de codigo para imprimir la lista simplemente le oredenamos 
#desempaquetar los datos del binario creado
print("\n\nLa lista de datos original ingresada es: ")
print(*lista_numeros,sep=",  ")
print("\nLa lista de datos sin números repetidos es: ")
print(*lista_nueva,sep=",  ")
print("\n")