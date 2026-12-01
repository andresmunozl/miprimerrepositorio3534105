print("########################################################")
print("          SISTEMA DE EVALUACIÓN DEL SERVICIO")
print("########################################################\n")

# Inicialización de variables
suma_calificaciones = 0
excelentes = 0
pesimos = 0

# Registro de 10 clientes
for cliente in range(10):

    calificacion = int(input(f"Ingrese la calificación del cliente {cliente + 1} (1-5): "))

    # Validar que la calificación esté dentro del rango permitido
    while calificacion < 1 or calificacion > 5:

        print("\nERROR: La calificación debe estar entre 1 y 5.")
        calificacion = int(input("Ingrese nuevamente una calificación válida: "))

    # Acumular calificaciones
    suma_calificaciones += calificacion

    # Contabilizar calificaciones extremas
    if calificacion == 5:
        excelentes += 1

    elif calificacion == 1:
        pesimos += 1

    print("Calificación registrada correctamente.")
    print("--------------------------------------------------------")

# Calcular promedio
promedio = suma_calificaciones / 10

# Mostrar resultados
print("\n########################################################")
print("                 RESULTADOS FINALES")
print("########################################################")
print(f"Clientes evaluados:       10")
print(f"Calificaciones excelentes: {excelentes}")
print(f"Calificaciones pésimas:    {pesimos}")
print(f"Total acumulado:           {suma_calificaciones}")
print(f"Promedio del servicio:     {promedio:.2f} / 5")
print("########################################################")