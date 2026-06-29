# Quest 25: The Number Wizard
# Goal: upgrade the guessing game to give "too high" / "too low" hints

secret_number = 14
guess = int(input("Guess the secret number: "))

while guess != secret_number:
    if guess > secret_number:
        print("Too high!")
    else:
        print("Too low!")
    guess = int(input("Try again: "))

print("You guessed it! The number was", secret_number)
