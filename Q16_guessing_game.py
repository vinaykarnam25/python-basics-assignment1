# Number Guessing Game
# User has 7 attempts to guess a random number between 1 and 100

import random

try:
    while True:
        secret_number = random.randint(1, 100)
        attempts_left = 7
        guessed_correctly = False

        print("\n--- NUMBER GUESSING GAME ---")
        print("Guess the number between 1 and 100")

        while attempts_left > 0:
            guess = int(input(f"Attempts remaining ({attempts_left}): Enter guess: "))

            if guess == secret_number:
                print("Congratulations! You guessed correctly.")
                guessed_correctly = True
                break
            elif guess < secret_number:
                print("Too low!")
            else:
                print("Too high!")

            attempts_left -= 1

        if not guessed_correctly:
            print("Game Over! The number was:", secret_number)

        play_again = input("Play again? (yes/no): ").lower()
        if play_again != "yes":
            break

except ValueError:
    print("Invalid input! Please enter numbers only.")