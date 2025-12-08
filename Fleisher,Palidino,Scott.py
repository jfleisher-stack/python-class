import random

def get_bounds():
  
    while True:
        try:
            low = int(input("Enter lower bound: "))
            high = int(input("Enter upper bound: "))
            if low < high:
                return low, high
            else:
                print("Lower bound must be less than upper bound.")
        except ValueError:
            print("Please enter whole numbers only.")

def get_guess(low, high):
    
    while True:
        try:
            guess = int(input(f"Guess a number between {low} and {high}: "))
            if low <= guess <= high:
                return guess
            else:
                print("Guess is not in range.")
        except ValueError:
            print("Please enter a whole number.")

def play_game():
    low, high = get_bounds()
    number = random.randint(low, high)
    attempts = 0
    previous_guesses = []

    print("\nI picked a number! Try to guess it.")

    while True:
        guess = get_guess(low, high)
        attempts += 1
        previous_guesses.append(guess)

        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print("\nCorrect!")
            print("You guessed it in", attempts, "attempts.")
            print("Your guesses were:", previous_guesses)
            break

def main():
    print("=== Number Guessing Game ===")

    while True:
        play_game()
        again = input("Play again? (y/n): ").lower()
        if again != "y":
            print("Goodbye!")
            break

main()