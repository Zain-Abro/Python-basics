def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


temperature = float(input("Celsius: "))
print(f"{celsius_to_fahrenheit(temperature):.2f} F")
