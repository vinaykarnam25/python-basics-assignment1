# Temperature Conversion Utility
# Menu driven program for converting temperature units

def celsius_to_fahrenheit(celsius_value):
    return (celsius_value * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit_value):
    return (fahrenheit_value - 32) * 5/9

def celsius_to_kelvin(celsius_value):
    return celsius_value + 273.15

def kelvin_to_celsius(kelvin_value):
    return kelvin_value - 273.15

try:
    while True:
        print("\n--- TEMPERATURE CONVERTER ---")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Exit")

        menu_choice = int(input("Select option: "))

        if menu_choice == 5:
            print("Exiting converter...")
            break

        temperature_input = float(input("Enter temperature value: "))

        if menu_choice == 1:
            print("Converted Temperature:", round(celsius_to_fahrenheit(temperature_input), 2))
        elif menu_choice == 2:
            print("Converted Temperature:", round(fahrenheit_to_celsius(temperature_input), 2))
        elif menu_choice == 3:
            print("Converted Temperature:", round(celsius_to_kelvin(temperature_input), 2))
        elif menu_choice == 4:
            print("Converted Temperature:", round(kelvin_to_celsius(temperature_input), 2))
        else:
            print("Invalid menu choice.")

except ValueError:
    print("Invalid numeric input.")