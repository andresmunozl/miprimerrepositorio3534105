lista_numeros=(12,7,9,20,33,8,15,4)
cantidad_pares=0
cantidad_impares=0
lista_pares=""
lista_impares=""

for numero in lista_numeros:
	if numero%2==0:
		cantidad_pares+=1
		lista_pares+=" "+str(numero)
	else:
		cantidad_impares+=1
		lista_impares+=" "+str(numero)
print("\nLa lista de números dada es:\n")
print(*lista_numeros,sep=",  ")
print("\n\nLos números pares son: ",lista_pares)
print("Los números impares son: ",lista_impares)
print("\n\nLa cantidad de números pares es: ",cantidad_pares,"\nLa cantidad de números impares es: ",cantidad_impares,"\n\n")