
# Variables acumuladoras
suma_primos = 0
suma_no_primos = 0

print("\n")
print("############################################################")
print("#                                                          #")
print("#             CLASIFICADOR DE NUMEROS PRIMOS               #")
print("#                                                          #")
print("############################################################")

print("\n                   INSTRUCCIONES")
print("------------------------------------------------------------")
print("Ingrese numeros para clasificarlos.")
print("Ingrese 0 para finalizar el programa.")
print("------------------------------------------------------------")

# Ciclo principal para recibir números
while True:

    numero = int(input("\nIngrese un numero: "))

    if numero == 0:
        break

    # Los números menores o iguales a 1 no son primos
    if numero <= 1:

        suma_no_primos += numero
        print("El numero no es primo.")

    else:

        es_primo = True

        # Ciclo anidado para comprobar si el número tiene divisores
        for divisor in range(2, numero):

            if numero % divisor == 0:
                es_primo = False
                break

        # Clasificar y acumular el número
        if es_primo:

            suma_primos += numero
            print("El numero es PRIMO.")

        else:

            suma_no_primos += numero
            print("El numero NO es primo.")

    print("------------------------------------------------------------")

# Mostrar resultados
print("\n")
print("############################################################")
print("#                                                          #")
print("#                    RESULTADO FINAL                       #")
print("#                                                          #")
print("############################################################")

print("\n                 RESUMEN DE ACUMULADORES")
print("------------------------------------------------------------")
print(f"Suma de numeros primos:      {suma_primos}")
print(f"Suma de numeros no primos:   {suma_no_primos}")
print("------------------------------------------------------------")

print("\n              PROGRAMA FINALIZADO")
print("############################################################")
