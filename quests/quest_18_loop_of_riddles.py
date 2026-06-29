# Quest 18: The Loop of Riddles
# Goal: keep asking the user to guess a secret number until they get it right

secret_number = 7
guess = int(input("Guess the secret number: "))

while guess != secret_number:
    guess = int(input("Wrong! Try again: "))

print("You guessed it! The number was", secret_number)
