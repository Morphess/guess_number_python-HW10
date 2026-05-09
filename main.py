import random

def guess_number_game():
    secret_number = random.randint(1, 100)
    max_attempts = 5

    print("Guess the number from 1 to 100.")
    print("You have 5 attempts.")

    for attempt in range(1, max_attempts + 1):
        try:
            user_guess = int(input(f"Attempt {attempt}: Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if user_guess == secret_number:
            print("Congratulations! You guessed the right number.")
            return
        elif user_guess > secret_number:
            print("Too high")
        else:
            print("Too low")

    print(f"Sorry, you've run out of attempts. The correct number was {secret_number}")

guess_number_game()