print("########################################################")
print("       APROXIMACIÓN DEL NÚMERO PI - SERIE DE LEIBNIZ")
print("########################################################\n")

# Solicitar la cantidad de iteraciones
iteraciones = int(input("Ingrese la cantidad de iteraciones para aproximar PI: "))

# Inicialización de variables
denominador = 1
suma = 0
signo = 1

# Cálculo de la serie matemática
for contador in range(iteraciones):

    suma += signo * (1 / denominador)

    denominador += 2

    # Alternar entre signo positivo y negativo
    if signo == 1:
        signo = -1
    else:
        signo = 1

# Aproximación final de PI
pi = 4 * suma

# Mostrar resultados
print("\n########################################################")
print("                 RESULTADO DEL CÁLCULO")
print("########################################################")
print(f"Iteraciones realizadas: {iteraciones}")
print(f"Valor aproximado de PI: {pi:.10f}")
print(f"Valor de referencia de PI: 3.1415926536")
print("########################################################")