
# Variables principales
meta_ahorro = float(input("Ingrese su meta de ahorro: $"))

saldo_actual = 0
meses_transcurridos = 0

print("\n")
print("############################################################")
print("#                                                          #")
print("#                 SIMULADOR DE AHORRO                      #")
print("#                                                          #")
print("############################################################")

print("\n                  PLAN DE AHORRO")
print("------------------------------------------------------------")
print(f"Meta establecida: ${meta_ahorro:,.0f}")
print("Ingrese valores positivos para ahorrar.")
print("Ingrese valores negativos para realizar retiros.")
print("------------------------------------------------------------")

# Ciclo para registrar los movimientos mensuales
while saldo_actual < meta_ahorro:

    meses_transcurridos += 1

    print(f"\nMES {meses_transcurridos}")
    movimiento = float(input("Ingrese el valor del movimiento: $"))

    # Actualizar el saldo según el movimiento
    saldo_actual += movimiento

    print("\nMOVIMIENTO REGISTRADO")
    print("------------------------------------------------------------")

    if movimiento > 0:

        print(f"Valor ahorrado: ${movimiento:,.0f}")

    elif movimiento < 0:

        print(f"Valor retirado: ${abs(movimiento):,.0f}")

    else:

        print("No se realizaron movimientos.")

    print(f"Saldo actual: ${saldo_actual:,.0f}")
    print("------------------------------------------------------------")

# Mostrar el resultado final
print("\n")
print("############################################################")
print("#                                                          #")
print("#                  META DE AHORRO ALCANZADA                #")
print("#                                                          #")
print("############################################################")

print("\n                 RESUMEN DE AHORRO")
print("------------------------------------------------------------")
print(f"Meta establecida:       ${meta_ahorro:,.0f}")
print(f"Saldo acumulado:        ${saldo_actual:,.0f}")
print(f"Meses transcurridos:    {meses_transcurridos}")
print(f"Excedente de la meta:   ${saldo_actual - meta_ahorro:,.0f}")
print("------------------------------------------------------------")

print("\n             ¡OBJETIVO DE AHORRO COMPLETADO!")
print("############################################################")
