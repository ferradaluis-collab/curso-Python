# evaluacion, promedio y estado del alumno
# se ingresa 3 notas y se promedian
Eva1 = float(input("ingrese la primera nota: "))
Eva2 = float(input("ingrese la segunda nota: "))
Eva3 = float(input("ingrese la tervera nota: "))

# Calculo promedio ( media aritmetica)
promedio = (Eva1 + Eva2 + Eva3) / 3

# estado del alumno
if promedio >= 4.0:
    print(f"promedio final: {promedio:.2f}")
    print("Alumno Aprobado!")
else:
    print(f"promedio final: {promedio:.2f}")
    print("Alumno Reprobado!")