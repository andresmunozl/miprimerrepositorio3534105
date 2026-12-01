import time

print("########################################################")
print("              CALCULADORA DE FACTORIAL")
print("########################################################\n")

# Solicitar y validar el número
numero = int(input("Ingrese un número entero positivo: "))

while numero < 0:
    print("\nERROR: El número no puede ser negativo.")
    numero = int(input("Ingrese nuevamente un número válido: "))

# Inicializar el acumulador
factorial = 1

print("\n########################################################")
print("             PROCESO DE MULTIPLICACIÓN")
print("########################################################\n")

# Calcular el factorial paso a paso
if numero == 0:
    print("El factorial de 0 es 1.")

else:
    for contador in range(1, numero + 1):

        factorial *= contador

        print(f"Paso {contador}: {factorial}")
        time.sleep(0.5)

# Mostrar resultado final
print("\n########################################################")
print("                  RESULTADO FINAL")
print("########################################################")
print(f"{numero}! = {factorial}")
print("########################################################")