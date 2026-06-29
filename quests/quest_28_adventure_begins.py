# Quest 28: The Adventure Begins
# Goal: a simple choose-your-own-adventure game with two endings

def forest():
    print("You are in a dark forest.")
    choice = input("Do you go 'north' or 'south'? ")
    if choice == "north":
        cave()
    else:
        village()

def cave():
    print("You found a cave full of treasure!")
    print("ENDING: You become rich. The End.")

def village():
    print("You arrive at a peaceful village.")
    print("ENDING: You settle down and live happily. The End.")

forest()
