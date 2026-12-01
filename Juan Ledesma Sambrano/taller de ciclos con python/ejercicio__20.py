print("########################################################")
print("             SISTEMA DE REGISTRO DE VENTAS")
print("########################################################\n")

# Inicialización de variables
subtotal = 0
total_descuentos = 0
total_articulos = 0
articulos_descuento = 0
articulos_sin_descuento = 0

# Registro de artículos
while True:

    respuesta = input("¿Desea registrar un artículo? (S/N): ").upper()

    if respuesta == "N":
        break

    elif respuesta == "S":

        precio = float(input("Ingrese el precio del artículo: $"))

        total_articulos += 1

        # Aplicar descuento individual
        if precio > 100000:

            descuento = precio * 0.10
            precio_final = precio - descuento

            total_descuentos += descuento
            articulos_descuento += 1

            print(f"Descuento aplicado: ${descuento:,.2f}")

        else:

            precio_final = precio
            articulos_sin_descuento += 1

            print("Este artículo no tiene descuento.")

        # Acumular el valor del artículo
        subtotal += precio
        print(f"Precio después del descuento: ${precio_final:,.2f}")

    else:
        print("Opción inválida. Ingrese S o N.")

    print("--------------------------------------------------------")

# Calcular el valor final
total_pagar = subtotal - total_descuentos

# Mostrar resumen de ventas
print("\n########################################################")
print("                RESUMEN DE VENTAS DEL DÍA")
print("########################################################")
print(f"Artículos registrados:       {total_articulos}")
print(f"Artículos con descuento:     {articulos_descuento}")
print(f"Artículos sin descuento:     {articulos_sin_descuento}")
print("--------------------------------------------------------")
print(f"Subtotal:                    ${subtotal:,.2f}")
print(f"Total ahorrado en descuentos: ${total_descuentos:,.2f}")
print("--------------------------------------------------------")
print(f"TOTAL A PAGAR:               ${total_pagar:,.2f}")
print("########################################################")