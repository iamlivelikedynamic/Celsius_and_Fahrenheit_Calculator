import random

computer = random.choice([-1 , 0 , 1 ])
print("Choose one of these")
print("*"*20)
print(" "*4,"s = Snake")
print(" "*4,"w = Water")
print(" "*4,"g = Gun")
print("*"*20)
youstr = input("Enter your choice : ")
youstr = input("Enter your choice : ")
youDict = {"s": 1 , "w": -1 , "g": 0}
reverseDict = {1 : "Snake" , -1 : "Water" , 0 : "Gun"}

you = youDict[youstr]

print(f"You Chose {reverseDict[you]} \nComputer Choose {reverseDict[computer]}")

if(computer == you):
    print("It's a Draw")
    
else:
    if(computer == -1 and you == 1):
        print("You Win! 🎉")
        print("Computer Lose! 😢")
    
    elif(computer == 0 and you == -1 ):
        print("You Win! 🎉")
        print("Computer Lose! 😢")
        
    elif(computer == 1 and you == 0 ):
        print("You Win! 🎉")
        print("Computer Lose! 😢")
        
    # else:
    #     print("Computer Wins! 😢")
    elif(computer == 1 and you == -1 ):
        print("You Lose! 😢")
        print("Computer Wins! 🎉")
        
    elif(computer == -1 and you == 0 ):
        print("You Lose! 😢")
        print("Computer Wins! 🎉")
        
    elif(computer == 0 and you == 1 ):
        print("You Lose! 😢")
        print("Computer Wins! 🎉")
    else:
        print("Something Went Wrong.")
    