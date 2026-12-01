
"""
    cambios realizados

en este ejercicio decidi implementar la dificulta n a trabaadores, por lo tanto el programa
permite calcular el salario de n trabajadores donde en el inicio pide el número de trabajadores

"""


# Tarifas laborales
valor_hora_normal = 5000
valor_hora_extra = 7500

# Variables acumuladoras
horas_normales = 0
horas_extras = 0

print("\n")
print("############################################################")
print("#                                                          #")
print("#                CALCULO DE SALARIO SEMANAL                #")
print("#                                                          #")
print("############################################################")

trabajadores=int(input("\na cuantos trabajadores les va a calcular el salario: "))

print("\n                 REGISTRO DE HORAS")
print("------------------------------------------------------------")
print("Ingrese las horas trabajadas durante los 5 dias.")
print("La jornada normal corresponde a 8 horas diarias.")
print("------------------------------------------------------------")


for trabajador in range(trabajadores):

    print("\n    CALCULO DEL SALARIO TRABAJADOR ",trabajador+1)

    # Registro de horas durante los cinco días
    for dia in range(5):

        horas_trabajadas = float(input(f"\nIngrese las horas del dia {dia + 1}: "))

        if horas_trabajadas > 8:

            horas_normales += 8
            horas_extras += horas_trabajadas - 8

        else:

            horas_normales += horas_trabajadas

        print("Horas registradas correctamente.")
        print("------------------------------------------------------------")

    # Cálculo de salarios
    salario_normal = horas_normales * valor_hora_normal
    salario_extra = horas_extras * valor_hora_extra

    salario_total = salario_normal + salario_extra

    # Mostrar resumen de la semana
    print("\n")
    print("############################################################")
    print("#                                                          #")
    print("#                  RESUMEN DE NOMINA                       #")
    print("#                                                          #")
    print("############################################################")

    print("\n            DETALLE DE LIQUIDACION TRABAJADOR ",trabajador+1)
    print("------------------------------------------------------------")
    print(f"Horas normales:       {horas_normales:.2f}")
    print(f"Horas extras:         {horas_extras:.2f}")
    print("------------------------------------------------------------")
    print(f"Valor horas normales: ${salario_normal:,.0f}")
    print(f"Valor horas extras:   ${salario_extra:,.0f}")
    print("------------------------------------------------------------")
    print(f"SALARIO TOTAL:        ${salario_total:,.0f}\n")
    print("############################################################")
