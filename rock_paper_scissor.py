import random

Items = ["rock", "paper", "scissor"]
for i in range(3):
    computer = random.choice(Items)
    User = input("rock, paper or scissor:").lower()
    print("COMPUTER CHOOSES", computer)
    if User == computer:
        print("Match Draw.....!")
    
    elif User == "paper" and computer == "rock":
        print("User Win!!!!!!") 
        break
    elif User == "rock" and computer == "scissor":
        print("User Win!!!!!!")
        break
    elif User == "scissor" and computer == "paper":
        print("User Win!!!!!!")
        break
    else :
        print("Computer Win!!!!!!(Next try", i + 1, "/3)")
    if i == 2:
        print("Game Over!")    
    
    