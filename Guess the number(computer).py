import random

computer = random.randint(1,10)
player=0
while player!=computer:
    player=int(input("Enter your choice: "))
    if player>computer:
        print("You guess is too high.")
    elif player<computer:
        print("You guess is too low.")
    else:
        print('you guess is correct')