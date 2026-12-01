def correr (nombre: str, marca_zapatos: str, tipo_hidratacion: str):
    print(f"el corredor de nombre {nombre} tiene zapatos {marca_zapatos} y su hidratacion es {tipo_hidratacion}")

for i in range(2):    
    name = input("¿cual es su nombre: ")
    marcaza = input("¿que marca de zapatos tiene?: ")
    tipoh = input("¿que tipo de hitratacion llevas?: ")
    correr(name, marcaza, tipoh)
