import time

# Variables principales
numero_secreto = 42
maximo_intentos = 7
intentos_realizados = 0
numero_adivinado = False

print("\n")
print("############################################################")
print("#                                                          #")
print("#                  ADIVINA EL NUMERO                       #")
print("#                                                          #")
print("############################################################")

print("\n                    BIENVENIDO")
print("------------------------------------------------------------")
print("Debes adivinar el numero secreto.")
print(f"Tienes un maximo de {maximo_intentos} intentos.")
print("------------------------------------------------------------")

# Ciclo para controlar los intentos
while intentos_realizados < maximo_intentos:

    numero_usuario = int(input("\nIngresa un numero: "))
    intentos_realizados += 1

    if numero_usuario == numero_secreto:

        numero_adivinado = True

        print("\n¡FELICITACIONES!")
        print("Has descubierto el numero secreto.")
        break

    else:

        # Mostrar pista después de una breve espera
        time.sleep(0.5)

        if numero_usuario < numero_secreto:
            print("\nPISTA: El numero secreto es MAYOR.")

        else:
            print("\nPISTA: El numero secreto es MENOR.")

        print(f"Intentos restantes: {maximo_intentos - intentos_realizados}")

    print("------------------------------------------------------------")

# Resultado final
print("\n")
print("############################################################")
print("#                                                          #")
print("#                    RESULTADO FINAL                       #")
print("#                                                          #")
print("############################################################")


#usamos verdad o mentira para asi mismo saver que letrero imprimir al final de juego
if numero_adivinado:

    print("\n¡JUEGO COMPLETADO CON EXITO!")
    print(f"Numero secreto: {numero_secreto}")
    print(f"Intentos utilizados: {intentos_realizados}")

else:

    print("\n¡SE HAN AGOTADO LOS INTENTOS!")
    print(f"El numero secreto era: {numero_secreto}")
    print(f"Intentos utilizados: {intentos_realizados}")

print("############################################################")
