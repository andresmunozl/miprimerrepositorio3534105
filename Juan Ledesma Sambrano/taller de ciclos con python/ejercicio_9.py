
"""Prueba de escritorio

numero_anterior = 1
numero_actual = 2

for = 2
            1
print( numero_anterior )
    2        =              1        +          1       
siguiente_numero = numero_anterior + numero_actual
       1                                           1
 numero_anterior = numero_actual
    2               2
 numero_actual = siguiente_numero

hice un seguimiento al comportamiento del primer número a mostar y la suma del seguiente para determinar la acumulacion 
correcta que luego se reemplza en el numero anterior
"""



import time

# Variables principales
limite = int(input("Ingrese la cantidad de terminos de Fibonacci: "))

numero_anterior = 0
numero_actual = 1
suma_total = 0

print("\n")
print("############################################################")
print("#                                                          #")
print("#                 SECUENCIA DE FIBONACCI                   #")
print("#                                                          #")
print("############################################################")

print("\n              GENERANDO SECUENCIA...")
print("------------------------------------------------------------")

# Generación de los términos de Fibonacci
for termino in range(limite):

    #calculamos la suma total de los número segun la impresion en pantalla
    suma_total += numero_anterior

    print(f"Termino {termino + 1}: {numero_anterior}")


    # Calcular el siguiente término
    siguiente_numero = numero_anterior + numero_actual

    numero_anterior = numero_actual
    numero_actual = siguiente_numero

    time.sleep(0.5)

# Mostrar resultados
print("\n")
print("############################################################")
print("#                                                          #")
print("#                  RESULTADO FINAL                         #")
print("#                                                          #")
print("############################################################")

print("\n                 RESUMEN DE SECUENCIA")
print("------------------------------------------------------------")
print(f"Cantidad de terminos: {limite}")
print(f"Suma total:           {suma_total:,}")
print("------------------------------------------------------------")

print("\n############################################################")
