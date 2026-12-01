def calcular_precio_final(precio, descuento):
    desc = precio*(descuento/100)
    preciof = precio - desc
    return preciof
while True:
    try:
        precio = float(input("ingrese valor del producto: "))
        if precio <= 0:
            print("el precio no puede ser menor ni igual a 0")
        else:
            break
    except ValueError:
        print("ingrese un dato valido por favor")
while True:
    try:
        descuento = float(input("ingrese el descuento en %: "))
        if descuento < 0:
            print("el descuento no puede ser menor a 0")
        else:
            break
    except ValueError:
        print("ingrese un dato valido por favor")
calcularpf = calcular_precio_final(precio, descuento)
print(f"el precio original fue {precio} el precio final con descuento fue {calcularpf}")


