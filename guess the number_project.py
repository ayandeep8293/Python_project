import random
target = random.randint(1, 100)
print("Welcome to Guess The Number")
while True:
    userchoice = input("Guess The Number or quite:")
        
    if(userchoice == "quite"):
        break
    userchoice = int(userchoice)
    if(userchoice == target):
        print("Sucess : Correct guess")
        break
    elif(userchoice < target):
        print("your number is too small take a bigger guess...")
    else:
        print("your number is too big, take a small guess...")
print("....Game Over....")