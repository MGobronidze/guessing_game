import random
import time
import math

def start_game():
    print("Welcome to the Advanced Guessing Challenge!")
    
    # Choose difficulty level
    difficulty = input("Choose difficulty (1, 2, or 3): ")
    if not difficulty.isdigit():
        difficulty = 1
    else:
        difficulty = int(difficulty)

    # Use 'math' to calculate the range: 10 to the power of difficulty
    max_range = math.pow(10, difficulty)
    secret_number = random.randint(1, int(max_range))
    
    # Time limit based on difficulty
    time_limit = 15 if difficulty == 1 else 10 if difficulty == 2 else 5
    
    print(f"I have chosen a number between 1 and {int(max_range)}.")
    print(f"You have {time_limit} seconds to find it!")
    
    start_time = time.time()
    attempts = 0

    while True:
        elapsed_time = time.time() - start_time
        remaining_time = time_limit - elapsed_time

        if remaining_time <= 0:
            print("TIME OVER!")
            print(f"The secret number was: {secret_number}")
            break

        print(f"Time remaining: {round(remaining_time, 1)}s")
        
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
        except ValueError:
            print("Invalid input! Enter a number.")
            continue

        if guess < secret_number:
            print("Higher!")
        elif guess > secret_number:
            print("Lower!")
        else:
            end_time = time.time()
            total_time = round(end_time - start_time, 2)
            print("CONGRATULATIONS!")
            print(f"You found the number {secret_number} in {attempts} attempts.")
            print(f"Total time taken: {total_time} seconds.")
            break

if __name__ == "__main__":
    start_game()