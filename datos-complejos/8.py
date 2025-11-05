stock = {}

print("=== SISTEMA DE GESTIÓN DE STOCK ===\n")

while True:
    print("\nOpciones:")
    print("1. Consultar stock de un producto")
    print("2. Agregar unidades a un producto existente")
    print("3. Agregar un nuevo producto")
    print("4. Ver todo el inventario")
    print("5. Salir")
    
    opcion = input("\nElige una opción: ")
    
    if opcion == '1':
        producto = input("Nombre del producto: ")
        if producto in stock:
            print(f"Stock de {producto}: {stock[producto]} unidades")
        else:
            print(f"El producto '{producto}' no existe en el inventario.")
    
    elif opcion == '2':
        producto = input("Nombre del producto: ")
        if producto in stock:
            unidades = int(input("Unidades a agregar: "))
            stock[producto] += unidades
            print(f"Stock actualizado. {producto}: {stock[producto]} unidades")
        else:
            print(f"El producto '{producto}' no existe. Usa la opción 3 para agregarlo.")
    
    elif opcion == '3':
        producto = input("Nombre del nuevo producto: ")
        if producto in stock:
            print(f"El producto '{producto}' ya existe. Usa la opción 2 para agregar unidades.")
        else:
            unidades = int(input("Stock inicial: "))
            stock[producto] = unidades
            print(f"Producto '{producto}' agregado con {unidades} unidades.")
    
    elif opcion == '4':
        if stock:
            print("\n=== INVENTARIO COMPLETO ===")
            for producto, cantidad in stock.items():
                print(f"{producto}: {cantidad} unidades")
        else:
            print("El inventario está vacío.")
    
    elif opcion == '5':
        print("Saliendo del sistema...")
        break
    
    else:
        print("Opción no válida. Intenta de nuevo.")