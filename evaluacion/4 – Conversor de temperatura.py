# conversion de Temperatura de C -> F
# (°C X 9/5) X 32
temperatura_celsius = input("ingresa la t° en °C: ")
temperatura_celsius = float(temperatura_celsius)
tempareatura_farenheit =round(temperatura_celsius * (9/5) +32)
print(f"la temperatura en °farenheit es: {tempareatura_farenheit}")
