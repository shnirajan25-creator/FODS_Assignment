import random

# Dice Guessing Game
def dice_guessing_game():
    # Step I & II: Generate random dice value (1 to 6)
    dice_value = random.randint(1, 6)
    
    # Step III: Ask player to guess
    guess = int(input("Guess the dice value (1-6): "))
    
    # Step IV & V: Check the guess
    if guess == dice_value:
        print("🎉 Correct! You guessed it! 🙂")  # Smiling face
    elif abs(guess - dice_value) == 1:
        print(f"Close! The dice was {dice_value}. 😐")  # Neutral face
    else:
        print(f"Sorry! The dice was {dice_value}. 😞")  # Wrong guess
    
# Run the game
dice_guessing_game()