import random

yourStr = input("Enter your choice: ")
youdict = {"s":-1, "w":0, "g":1}

computer = random.choice([-1, 0, 1])
reversedict = {-1:"snake", 0:"water", 1:"gun"}

you = youdict[yourStr]#to get user value for the logic

print(f"You choose {reversedict[you]}\nComputer choose {reversedict[computer]}")

if(computer==you):#Same input -> Draw
    print("Draw")
else:#Win/lose cases
    if(computer==-1 and you==0):
        print("You lose")
    elif(computer==-1 and you==1):
        print("You win!")
    elif(computer==0 and you==-1):
        print("You win!")
    elif(computer==0 and you==1):
        print("You lose")
    elif(computer==1 and you==-1):
        print("You lose")
    elif(computer==1 and you==0):
        print("You win!")