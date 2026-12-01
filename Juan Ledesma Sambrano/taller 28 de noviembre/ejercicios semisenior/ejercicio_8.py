matriz = list()

# 1. Captura de la matriz 3x3
print("\nIngrese los valores de la matriz 3x3:\n\n")
for i in range(3):
    print("--------------------------------------------------\n")
    print(f"    Ingrese los valores de la fila {i+1}\n")
    fila = list()
    for j in range(3):
        valor = int(input(f"Posición [{i + 1}][{j + 1}]: "))
        fila.append(valor)
    matriz.append(fila)
    print("\n--------------------------------------------------\n")

# 2. Mostrar la matriz en forma de tabla
print("\n=========================")
print("      MATRIZ 3x3         ")
print("=========================")
for i in range(3):
    print("   |", end=" ")
    for j in range(3):
        print(matriz[i][j], end="\t")
    print("|")
print("=========================")

# 3. Cálculo integral en un solo recorrido (filas, columnas y ambas diagonales)
suma_filas = [0, 0, 0]
suma_columnas = [0, 0, 0]
diag_principal = 0
diag_secundaria = 0

for i in range(3):
    for j in range(3):
        dato = matriz[i][j]
        
        # Acumulamos fila y columna según su índice
        suma_filas[i] += dato
        suma_columnas[j] += dato
        
        # Diagonal principal: fila y columna son iguales (0,0 - 1,1 - 2,2)
        if i == j:
            diag_principal += dato
            
        # Diagonal secundaria: la suma de índices siempre es N - 1 (0+2=2, 1+1=2, 2+0=2)
        if i + j == 2:
            diag_secundaria += dato

# 4. Mostrar resultados
print("\n--- SUMA DE FILAS ---")
for i in range(3):
    print(f"Fila {i + 1}: {suma_filas[i]}")

print("\n--- SUMA DE COLUMNAS ---")
for j in range(3):
    print(f"Columna {j + 1}: {suma_columnas[j]}")

print("\n--- DIAGONALES ---")
print("Diagonal principal:", diag_principal)
print("Diagonal secundaria:", diag_secundaria)

# 5. Validación de cuadrado mágico (todos deben igualar el valor referencia)
referencia = diag_principal
es_magico = True

if diag_secundaria != referencia:
    es_magico = False
else:
    for k in range(3):
        if suma_filas[k] != referencia or suma_columnas[k] != referencia:
            es_magico = False
            break

print("\n===================================")
if es_magico:
    print("RESULTADO: ¡ES UN CUADRADO MÁGICO! (Suma mágica =", referencia, ")")
else:
    print("RESULTADO: NO es un cuadrado mágico.")
print("===================================")
