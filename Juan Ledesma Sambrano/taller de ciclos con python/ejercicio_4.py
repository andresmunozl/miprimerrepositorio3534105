# Variables principales
precio_bebida = 1500
dinero_acumulado = 0
monedas_ingresadas = 0

print("\n")
print("############################################################")
print("#                                                          #")
print("#                  MAQUINA EXPENDEDORA                     #")
print("#                                                          #")
print("############################################################")

print("\n                    BIENVENIDO")
print("------------------------------------------------------------")
print(f"Valor de la bebida: ${precio_bebida:,}")
print("Monedas aceptadas: $100, $200 y $500")
print("------------------------------------------------------------")

cantidad_bebida = int(input("\ncuantas bebidas desea: "))

# Recepción y validación de monedas
while dinero_acumulado < precio_bebida*cantidad_bebida:

    contador_bebida=0

    moneda = int(input("\nIngrese una moneda: $"))

    if moneda == 100 or moneda == 200 or moneda == 500:

        dinero_acumulado += moneda
        monedas_ingresadas += 1

        print("\n¡MONEDA ACEPTADA!")
        print(f"Dinero acumulado: ${dinero_acumulado:,}")

        #vaidamos el momento exacto en que se hace paga la bebida por precio individual
        if dinero_acumulado%precio_bebida==0:

            #usamos un acumulador que incrementa cuando se llega al precio individual y mostramos el mensaje en pantalla
            contador_bebida+=1
            print("Ya esta paga su bebidad número ",contador_bebida)


    else:

        print("\n¡MONEDA NO VALIDA!")
        print("Solo se aceptan monedas de $100, $200 o $500.")

    print("------------------------------------------------------------")

# Cálculo del cambio
cambio = dinero_acumulado - precio_bebida

# Resumen de la compra
print("\n")
print("############################################################")
print("#                                                          #")
print("#               ¡COMPRA REALIZADA CON EXITO!               #")
print("#                                                          #")
print("############################################################")

print("\n                    RESUMEN DE COMPRA")
print("------------------------------------------------------------")
print(f"Cantidad de bebidas:        ${cantidad_bebida:,}")
print(f"Precio de la bebida:        ${precio_bebida:,}")
print(f"Dinero ingresado:           ${dinero_acumulado:,}")
print(f"Monedas validas recibidas:  {monedas_ingresadas}")
print(f"Cambio a devolver:          ${cambio:,}")
print("------------------------------------------------------------")

print("\n                  ¡DISFRUTE SU BEBIDA!")
print("############################################################")
