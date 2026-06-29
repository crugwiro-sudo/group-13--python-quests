# Quest 29: The Code Breaker
# Goal: give the user 3 attempts to guess a secret code

secret_code = 42
attempts = 0
max_attempts = 3
guessed_correctly = False

while attempts < max_attempts:
    guess = int(input("Enter the secret code: "))
    attempts = attempts + 1

    if guess == secret_code:
        print("Correct! You cracked the code.")
        guessed_correctly = True
        break
    else:
        print("Wrong code. Attempts left:", max_attempts - attempts)

if not guessed_correctly:
    print("Out of attempts. The code was", secret_code)
