# calcular sueldo liquido empresa X
# se debe calcular el sueldo liquido a patir del sueldo bruto
# menos el 21.5% de impuestos.
# agregar bono segun lo siguiente:
# inferior a 600 mil el bono es de 20 mil
# entre 600 mil y 900 mil el bono es de 25 mil
# superior a 900 mil el bono es de 30 mil
# calcular el sueldo liquido a partir del sueldo base mas los bonos

numero_de_empleados = int(input("ingrese numero de empleados: "))
for contador in range (0, numero_de_empleados):
    sueldo_bruto = float(input("ingrese el sueldo bruto del empleado: $"))
    if sueldo_bruto < 600000:
        sueldo_bruto_bono = 20000 + sueldo_bruto
    elif 600000 <= sueldo_bruto <= 900000:
        sueldo_bruto_bono = 25000 + sueldo_bruto
    else:
        sueldo_bruto_bono = 30000 + sueldo_bruto
    print(f" el sueldo bruto final del empleado mas bono es: ${sueldo_bruto_bono}")
    descuento_impuestos = sueldo_bruto * 0.215
    sueldo_liquido = sueldo_bruto_bono - descuento_impuestos
    print(f"el sueldo liquido total del empleado menos impuestos es: {sueldo_liquido}")