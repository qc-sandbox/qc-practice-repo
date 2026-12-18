def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    celsius = float(input("Temperature in Celsius: "))
    print(f"{celsius_to_fahrenheit(celsius):.2f} Fahrenheit")
