# convertidorTemperatura.py

print("=== CONVERTIDOR DE TEMPERATURA ===")
print("1. Convertir de Celsius a Fahrenheit")
print("2. Convertir de Celsius a Kelvin")
print("3. Salir")

opcion = input("Seleccione una opción (1-3): ")

match opcion:
    case "1":
        celsius = float(input("Ingrese la temperatura en °C: "))

        if celsius < -273.15:
            print("Error: Temperatura inválida.")
        else:
            fahrenheit = (celsius * 9 / 5) + 32
            print("Temperatura en Fahrenheit:", fahrenheit, "°F")

    case "2":
        celsius = float(input("Ingrese la temperatura en °C: "))

        if celsius < -273.15:
            print("Error: Temperatura inválida.")
        else:
            kelvin = celsius + 273.15
            print("Temperatura en Kelvin:", kelvin, "K")

    case "3":
        print("Gracias por usar el programa.")

    case _:
        print("Opción inválida.")
