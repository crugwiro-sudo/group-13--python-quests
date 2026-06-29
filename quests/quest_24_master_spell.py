# Quest 24: The Master Spell
# Goal: call one function from inside another

def ask_for_age():
    age = int(input("Enter your age: "))
    return age

def can_they_vote(age):
    if age >= 18:
        print("You can vote.")
    else:
        print("You cannot vote yet.")

user_age = ask_for_age()
can_they_vote(user_age)
