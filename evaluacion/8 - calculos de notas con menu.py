def mostrar_menu():
    print("\nMENÚ DE OPERACIONES")
    print("1. Agregar nota")
    print("2. Quitar nota")
    print("3. Mostrar notas")
    print("4. Mostrar promedio")
    print("5. Salir")


def agregar_nota(notas):
    try:
        nota = float(input("Ingrese la nota: "))
        if 1.0 <= nota <= 7.0:
            notas.append(nota)
            print("✅ Nota agregada correctamente.")
        else:
            print("⚠️ La nota debe estar entre 1.0 y 7.0.")
    except ValueError:
        print("⚠️ Debe ingresar un número válido.")


def quitar_nota(notas):
    if notas:
        try:
            nota = float(input("Ingrese la nota a quitar: "))
            if nota in notas:
                notas.remove(nota)
                print("🗑️ Nota eliminada correctamente.")
            else:
                print("⚠️ La nota no existe en la lista.")
        except ValueError:
            print("⚠️ Debe ingresar un número válido.")
    else:
        print("⚠️ No hay notas para eliminar.")


def mostrar_notas(notas):
    if notas:
        print("📋 Notas del estudiante:")
        for i, nota in enumerate(notas, start=1):
            print(f"{i}. {nota}")
    else:
        print("⚠️ No hay notas registradas.")


def mostrar_promedio(notas):
    if notas:
        promedio = sum(notas) / len(notas)
        print(f"📊 Promedio del estudiante: {promedio:.2f}")
    else:
        print("⚠️ No hay notas para calcular promedio.")


# Programa principal
notas = []
opcion = 0

while opcion != 5:
    mostrar_menu()
    try:
        opcion = int(input("Seleccione una opción: "))
        if opcion == 1:
            agregar_nota(notas)
        elif opcion == 2:
            quitar_nota(notas)
        elif opcion == 3:
            mostrar_notas(notas)
        elif opcion == 4:
            mostrar_promedio(notas)
        elif opcion == 5:
            print("👋 Programa finalizado.")
        else:
            print("⚠️ Opción inválida.")
    except ValueError:
        print("⚠️ Debe ingresar un número entero.")
