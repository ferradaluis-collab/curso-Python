# Lista donde se guardan los artículos
inventario = []

def agregar_articulo():
    codigo = int(input("Ingrese código del artículo: "))
    nombre = input("Ingrese nombre del artículo: ")
    stock = int(input("Ingrese stock: "))
    departamento = input("Ingrese departamento: ")

    articulo = [codigo, nombre, stock, departamento]
    inventario.append(articulo)
    print("Artículo agregado correctamente\n")


def eliminar_articulo():
    codigo = int(input("Ingrese código del artículo a eliminar: "))
    encontrado = False

    for articulo in inventario:
        if articulo[0] == codigo:
            inventario.remove(articulo)
            print("Artículo eliminado\n")
            encontrado = True
            break

    if not encontrado:
        print("Artículo no encontrado\n")


def buscar_articulo():
    codigo = int(input("Ingrese código del artículo a buscar: "))
    encontrado = False

    for articulo in inventario:
        if articulo[0] == codigo:
            print("Código:", articulo[0])
            print("Nombre:", articulo[1])
            print("Stock:", articulo[2])
            print("Departamento:", articulo[3])
            print()
            encontrado = True
            break

    if not encontrado:
        print("Artículo no encontrado\n")


def modificar_stock():
    codigo = int(input("Ingrese código del artículo: "))
    encontrado = False

    for articulo in inventario:
        if articulo[0] == codigo:
            nuevo_stock = int(input("Ingrese nuevo stock: "))
            articulo[2] = nuevo_stock
            print("Stock actualizado\n")
            encontrado = True
            break

    if not encontrado:
        print("Artículo no encontrado\n")


def mostrar_menu():
    print("MENÚ INVENTARIO")
    print("1. Agregar artículo")
    print("2. Eliminar artículo")
    print("3. Buscar artículo")
    print("4. Modificar stock")
    print("5. Salir")


# Programa principal
opcion = 0

while opcion != 5:
    mostrar_menu()
    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        agregar_articulo()
    elif opcion == 2:
        eliminar_articulo()
    elif opcion == 3:
        buscar_articulo()
    elif opcion == 4:
        modificar_stock()
    elif opcion == 5:
        print("Saliendo del programa...")
    else:
        print("Opción inválida\n")
