try:
    celsius = float(input("Enter temperature in Celsius: "))
except ValueError:
    print("Please enter a valid number")
else:
    fahrenheit = (celsius * 9 / 5) + 32
    kelvin = celsius + 273.15
    print(f"Fahrenheit: {fahrenheit:.2f}")
    print(f"Kelvin: {kelvin:.2f}")
