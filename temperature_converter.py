def temp_cvt(Celsius):
    Fahrenheit = (Celsius * 9/5) + 32
    return Fahrenheit

if __name__ == "__main__":
    Temp = int(input("Enter Temperature in Celsius: "))

    result = temp_cvt(Temp)
    print(Temp,"°C is equal to ", result, "°F")