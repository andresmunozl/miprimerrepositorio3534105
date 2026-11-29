productos = list()
cantidades = list()

while True:
    print("\n===================================")
    print("        MENÚ DE INVENTARIO         ")
    print("===================================")
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Actualizar cantidad")
    print("4. Eliminar producto")
    print("5. Salir")
    print("-----------------------------------")
    
    opcion = input("Seleccione una opción (1-5): ")

    if opcion == "5":
        print("\nSaliendo del sistema...")
        break

    if opcion == "1" or opcion == "2" or opcion == "3" or opcion == "4":
        nombre = input("\nIngrese el nombre del producto: ")
        
        # Búsqueda manual: recorremos la lista buscando coincidencia exacta
        indice = -1
        for i in range(len(productos)):
            if productos[i] == nombre:
                indice = i
                break

        if opcion == "1":
            if indice != -1:
                print("Aviso: El producto ya está registrado.")
            else:
                cantidad = int(input("Ingrese la cantidad inicial: "))
                if cantidad >= 0:
                    productos.append(nombre)
                    cantidades.append(cantidad)
                    print("Producto agregado correctamente.")
                else:
                    print("Error: La cantidad inicial no puede ser negativa.")

        elif opcion == "2":
            if indice != -1:
                print("Resultado:", productos[indice], "->", cantidades[indice], "unidades")
            else:
                print("No encontrado.")

        elif opcion == "3":
            if indice != -1:
                cambio = int(input("Ingrese unidades a sumar (+) o restar (-): "))
                nueva_cantidad = cantidades[indice] + cambio
                
                if nueva_cantidad >= 0:
                    cantidades[indice] = nueva_cantidad
                    print("Cantidad actualizada correctamente.")
                else:
                    print("Error: Stock insuficiente. Disponible:", cantidades[indice])
            else:
                print("No encontrado.")

        elif opcion == "4":
            if indice != -1:
                # Eliminación manual desplazando elementos hacia la izquierda y quitando el último
                for i in range(indice, len(productos) - 1):
                    productos[i] = productos[i + 1]
                    cantidades[i] = cantidades[i + 1]
                
                del productos[len(productos) - 1]
                del cantidades[len(cantidades) - 1]
                print("Producto eliminado correctamente.")
            else:
                print("No encontrado.")

        # Impresión limpia del inventario completo
        print("\n-----------------------------------")
        print("         INVENTARIO ACTUAL         ")
        print("-----------------------------------")
        if len(productos) == 0:
            print("         Inventario vacío          ")
        else:
            for i in range(len(productos)):
                print(i + 1, ".", productos[i], "\t| Cantidad:", cantidades[i])
        print("-----------------------------------")
    else:
        print("\nOpción inválida. Intente de nuevo.")
