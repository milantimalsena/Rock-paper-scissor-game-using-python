import random

"Rock paper scssiorsing python game using python"

# "1=Rock", "2=Paper", "3=Scissor"

computer = random.choice([1, 2, 3])


gamedict = {"r":1, "p":2, "s":3}
revgamedict ={1:"rock", 2:"paper", 3:"scissor"}


playerchoice = input("Enter your choice: ")

# revdict =
player = gamedict[playerchoice]


print(f"Your choice is {revgamedict[player]}\n and computer choice is {revgamedict[computer]}")

if player == computer:
    print("You both chose the same thing! It's a tie!")

else:
 if player ==1 and computer ==2:
    print("you  lose!")
 elif player == 2 and computer == 1:
        print("You Won!")
 
    

 elif  player == 1 and computer == 3:

        print("you won!")
 elif player == 3 and computer == 1:
        print("you lose!")
        

 elif  player == 2 and computer == 1:
     print("You Won!")

 elif player == 2 and computer ==3:
     print("you lose")
 
 elif  player == 3  and computer == 2:
  print("you won!")

 elif   player == 3 and computer == 1:

    print("You lose!")

 else:
  print("Invalid choice! Try again.")



