import random
import os
from datetime import datetime

def guessing_game():
    # Generate random number
    secret_number = random.randint(1, 100)
    attempts = 0
    game_log = []

    print("🎯 Welcome to the Guessing Game!")
    print("Guess a number between 1 and 100")

    game_log.append("Guessing Game Started")
    game_log.append(f"Date & Time: {datetime.now()}")
    game_log.append("Secret number generated between 1 and 100\n")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("⚠ Please enter a number between 1 and 100.")
                game_log.append(f"Attempt {attempts}: Invalid range ({guess})")
                continue

            if guess < secret_number:
                print("📉 Too low!")
                game_log.append(f"Attempt {attempts}: {guess} - Too Low")
            elif guess > secret_number:
                print("📈 Too high!")
                game_log.append(f"Attempt {attempts}: {guess} - Too High")
            else:
                print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
                game_log.append(f"Attempt {attempts}: {guess} - Correct")
                game_log.append(f"\nTotal Attempts: {attempts}")
                break

        except ValueError:
            print("❌ Please enter a valid number.")
            game_log.append(f"Attempt {attempts + 1}: Invalid input")

    # Create output folder if not exists
    if not os.path.exists("output"):
        os.makedirs("output")

    # Save result to file
    with open("output/result.txt", "w") as file:
        file.write("\n".join(game_log))

    print("📁 Game results saved in output/result.txt")

# Run the game
if __name__ == "__main__":
    guessing_game()