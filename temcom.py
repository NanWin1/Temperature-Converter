def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
    
def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9
    
while True:
    print("\nOptions:")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit!")
    
    choice = input("Choose (1/2/3)!")
    
    if choice == "1":
        try:
            celsius = float(input("Enter Celsius:"))
            f = celsius_to_fahrenheit(celsius)
            print(F"{celsius}°C = {f:.2f}°F")
        except ValueError:
            print("Enter a number!")
            
    elif choice == "2":
        try:
            fahrenheit = float(input("Enter Fahrenheit:"))
            c = fahrenheit_to_celsius(fahrenheit)
            print(f"{fahrenheit}°F = {c:.2f}°C")
        except ValueError:
            print("Enter a number!")
            
    elif choice == "3":
        print("Goodbye!")
        break
        
    else:
        print("Enter a valid number like 1, 2 or 3!")
        
        
        
            