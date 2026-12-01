nombres = list()
notas = list()

# 1. Captura con validación de rango (0.0 a 5.0)
for i in range(5):
    nombre = input(f"\nIngrese el nombre de la persona {i + 1}: ")
    
    while True:
        nota = float(input(f"Ingrese la nota de {nombre} (0.0 a 5.0): "))
        if 0.0 <= nota <= 5.0:
            break
        print("Error: La nota debe estar entre 0.0 y 5.0.")
        
    nombres.append(nombre)
    notas.append(nota)

# 2. Procesamiento integral en un solo recorrido (aprobados, nota mayor, índice y suma)
nota_mayor = notas[0]
indice_mayor = 0
suma_notas = 0

print("\n\n\n--- ESTUDIANTES APROBADOS (Nota >= 3.0) ---")
for i in range(len(notas)):
    suma_notas += notas[i]
    
    if notas[i] >= 3.0:
        print(f"- {nombres[i]}: {notas[i]}")
        
    if notas[i] > nota_mayor:
        nota_mayor = notas[i]
        indice_mayor = i

print("\n\n--- RESUMEN GENERAL ---\n")
print(f"Nota más alta: {nombres[indice_mayor]} con {nota_mayor} (posición {indice_mayor + 1})")
print(f"Promedio general: {suma_notas / len(notas):.2f}")
