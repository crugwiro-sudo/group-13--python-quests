# Quest 22: The Personalized Scroll
# Goal: write a function that takes parameters

def personalized_greeting(name, quest):
    print(f"Hello {name}, may your quest to {quest} be successful.")

user_name = input("What is your name? ")
user_quest = input("What is your quest? ")

personalized_greeting(user_name, user_quest)
