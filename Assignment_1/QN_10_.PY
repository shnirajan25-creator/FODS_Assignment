import random

# Generate random number between 1 and 50
secret_number = random.randint(1, 50)

max_attempts = 7
attempt = 0

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 50")
print("You have 7 attempts.\n")

while attempt < max_attempts:
    guess = int(input("Enter your guess: "))
    attempt += 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Correct! You guessed the number in", attempt, "attempt(s).")
        break

    print("Attempts left:", max_attempts - attempt)

# If user fails
if guess != secret_number:
    print("\nGame Over! The correct number was:", secret_number)