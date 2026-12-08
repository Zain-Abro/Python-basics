celsius_text = input("Enter temperature in Celsius: ").strip()

if celsius_text.lstrip("-").replace(".", "", 1).isdigit():
    celsius = float(celsius_text)
    fahrenheit = (celsius * 9 / 5) + 32
    kelvin = celsius + 273.15
    print(f"Fahrenheit: {fahrenheit:.2f}")
    print(f"Kelvin: {kelvin:.2f}")
else:
    print("Please enter a valid number")
