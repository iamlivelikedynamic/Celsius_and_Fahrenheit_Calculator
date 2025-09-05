def c_to_f(celsius):
    return (celsius * 9/5) + 32

def f_to_c(fahrenheit):
    return (fahrenheit - 32) * 5/9

def main():
    while True:
        print("Choose Fahrenheit = '1'")
        print("Choose Celsius    = '2'")
        
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input! Please enter 1 or 2.\n")
            continue

        if choice == 1:
            print("-" * 80)
            print("\t\t\t--Converting Celsius to Fahrenheit--")
            print("-" * 80)
            try:
                celsius = float(input("Enter your observation in Celsius: "))
                fahrenheit = c_to_f(celsius)
                print(f"The value in Fahrenheit is: {round(fahrenheit, 2)}")
            except ValueError:
                print("Invalid input! Please enter a number.")
                
        elif choice == 2:
            print("-" * 80)
            print("\t\t\t--Converting Fahrenheit to Celsius--")
            print("-" * 80)
            try:
                fahrenheit = float(input("Enter your observation in Fahrenheit: "))
                celsius = f_to_c(fahrenheit)
                print(f"The value in Celsius is: {round(celsius, 2)}")
            except ValueError:
                print("Invalid input! Please enter a number.")
        else:
            print("Invalid choice! Please enter 1 or 2.")
            continue

        print("=" * 60)
        repeat = input("Do you want to repeat? (yes/no): ").strip().lower()
        if repeat != "yes":
            print("-" * 60)
            print("Program stopped. Thank you!")
            print("-" * 60)
            break
        print("\n" * 2)

# Run the program
main()
