import random

while True:
    choice= (input("Want to roll the dice(y/n): ")).lower() #.lower() takes only lowercase as input
    if choice=="y" or choice=="Y":
        die1= random.randint(1, 6)
        die2= random.randint(1, 6)
        print(f"({die1}, {die2})")  #Here f means formatting the strings using var.
    elif choice=="n" or choice=="N":
        print("Thanks for playing:) ")
        break
    else:
        print("Wrong choice, please enter the correct choice")
