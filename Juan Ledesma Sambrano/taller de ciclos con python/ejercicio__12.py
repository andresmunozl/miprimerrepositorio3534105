
# Variables acumuladoras y de control
suma_edades = 0
cantidad_personas = 0
mayores_edad = 0

estatura_maxima = 0
edad_persona_mas_alta = 0

print("\n")
print("############################################################")
print("#                                                          #")
print("#               REGISTRO DE PERSONAS                       #")
print("#                                                          #")
print("############################################################")

print("\n                  INSTRUCCIONES")
print("------------------------------------------------------------")
print("Ingrese la edad y estatura de cada persona.")
print("Ingrese una edad negativa para finalizar.")
print("------------------------------------------------------------")

# Ciclo para registrar los datos de las personas
while True:

    edad = int(input("\nIngrese la edad de la persona: "))

    if edad < 0:
        break

    estatura = float(input("Ingrese la estatura en metros: "))

    # Actualizar acumuladores y contador
    suma_edades += edad
    cantidad_personas += 1

    # Contabilizar personas mayores de edad
    if edad >= 18:
        mayores_edad += 1

    # Identificar a la persona más alta
    if estatura > estatura_maxima:

        estatura_maxima = estatura
        edad_persona_mas_alta = edad

    print("\n¡REGISTRO COMPLETADO!")
    print("------------------------------------------------------------")

# Calcular el promedio de edad
if cantidad_personas > 0:

    promedio_edad = suma_edades / cantidad_personas

    # Mostrar resultados
    print("\n")
    print("############################################################")
    print("#                                                          #")
    print("#                   RESULTADO FINAL                        #")
    print("#                                                          #")
    print("############################################################")

    print("\n                 RESUMEN DE REGISTROS")
    print("------------------------------------------------------------")
    print(f"Personas registradas:       {cantidad_personas}")
    print(f"Promedio de edad:           {promedio_edad:.2f} años")
    print(f"Estatura maxima:            {estatura_maxima:.2f} metros")
    print(f"Edad de la persona mas alta: {edad_persona_mas_alta} años")
    print(f"Personas mayores de edad:   {mayores_edad}")
    print("------------------------------------------------------------")

else:

    print("\nNo se registraron personas.")
    print("No es posible calcular el promedio de edad.")

print("\n############################################################")
print("#                 PROGRAMA FINALIZADO                      #")
print("############################################################")
