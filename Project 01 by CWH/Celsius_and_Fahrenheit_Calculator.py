
def celsiustofahrenheit():
    print("Choose Fahrenheit = '1' " )
    print("Choose Celsius    = '2' " )
    Choice = int(input("Enter Your chooise : "))
    # Chooise_Fahrenheit = 1
    # Chooise_Celsius = 2
    if(Choice == 1):
            print("-"*80)
            print("\t\t\t--Converting Celsius to Fahrenheit-- ")
            print("-"*80)
            celsius =int(input("Enter your Observation in celsius : "))
            fahrenheit = (celsius * 9/5) + 32
            print(f"The value in Fahrenheit is : {round(fahrenheit,2)}°F ")
            print("="*60)
            print("")
            print("")
            print("="*60)
            # print("Do you want to repeat? (yes/no) ...")
            # print("yes --> for repeat")
            # print("no --> for end this program")
            take_input = input("Do you want to repeat? (yes/no):")
            print("-"*30)
            if(take_input == "yes"):
                print("Your Program is run once again....")
                print("-"*30)
                celsiustofahrenheit()
            else:
                print("-"*60)
                print("Your Choice is 'no' so the program is stop" )
                print("-"*60)
            # return fahrenheit      
    elif(Choice == 2):
            print("-"*80)
            print("--\t\t\tConverting Fahrenheit to Celsius--")
            print("-"*80)
            fahrenheit =int(input("Enter your Observation in Fahrenheit : "))
            celsius = 5/9*(fahrenheit-32)
            print(f"The value in Celsius is :{round(celsius,2)}°C ")
            # celsiustofahrenheit()
            # return celsius
            print("="*60)
            print("")
            print("")
            
            print("="*60)
            # print("if you want to repeat this observation...")
            # print("yes --> for repeat")
            # print("no --> for end this program")
            take_input = input("Do you want to repeat? (yes/no):")
            print("-"*30)
            if(take_input == "yes"):
                print("Your Program is run once again")
                print("-"*30)
                celsiustofahrenheit()
            else:
                print("-"*60)
                print("Your Choice is 'no' so the program is stop" )
                print("Thank You! ")
                print("-"*60)
        
    

celsiustofahrenheit()
    
    