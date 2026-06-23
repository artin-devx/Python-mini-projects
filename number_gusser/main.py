import random
from enum import Enum


class Result(Enum):
    EQUAL = 1
    TOO_LOW = 2
    TOO_HIGH = 3


def random_number(start: int = 0, stop: int = 100) -> int:
    """
    Generate a random number between start and stop.

    :param int start: Lower bound of the range, defaults to 0.
    :param int stop: Upper bound of the range, defaults to 100.
    :return int: A random integer between start and stop.
    """
    return random.randint(start, stop)


def evaluate_guess(user_guess: int, target_number: int) -> Result:
    """
    Compare the user's guess with the target number.

    :param int user_guess: Number entered by the user.
    :param int computer_number: The target number.
    :return Result: Comparison result (EQUAL, TOO_LOW, or TOO_HIGH).
    """
    if user_guess == target_number:
        return Result.EQUAL
    elif user_guess < target_number:
        return Result.TOO_LOW
    else:
        return Result.TOO_HIGH    


def calculate_score(attempts: int) -> int:
    """
    Calculate the player's score based on the number of attempts.

    :param int attempts: Number of guesses made by the player.
    :return int: Calculated score.
    """
    return max(100 - (attempts - 1) * 10, 0)


def save_score(score: int, file_path: str = "number_gusser/score.txt") -> None:
    """
    Save a score to the score file.

    :param int score: Score to be save.
    :param str file_path: Path to the score file, defaults to "number_gusser/score.txt".
    """
    with open(file_path, 'a') as score_file:
        score_file.write(f'{score}\n')


def get_best_score(file_path: str = "number_gusser/score.txt") -> int:
    """
    Get the highest score stored in the score file.

    :param str file_path: Path to the score file, defaults to "number_gusser/score.txt"
    :return int: Highest score found in the file.
    """
    try:
        with open(file_path, 'r') as file:
            scores = [int(line.strip()) for line in file if line.strip()]
        
        return max(scores) if scores else 0
    
    except FileNotFoundError:
        return 0


def start_game() -> None:
    """
    Start and manage the number guessing game.
    """
    target_number = random_number()
    attempt = 0
    while True:
        try:
            user_guess = int(input("Enter a number between 1 to 100(0 for Exit): "))
            
            if not 0 <= user_guess <= 100:
                print("Please enter a number between 0 and 100.")
                continue

            if user_guess == 0:
                print("Thank you for playing the game. Goodbye.")
                break
            
            attempt += 1
            score = calculate_score(attempts=attempt)
            result = evaluate_guess(user_guess=user_guess, target_number=target_number)
            if result == Result.TOO_LOW:
                print("Your guess is too low.")
            
            elif result == Result.TOO_HIGH:
                print("Your guess is too high.")
            
            else:
                print("Congratulations. You won!")
                save_score(score=score)
                print(f"Your Score is: {score}")
                print(f"Beast Score in {get_best_score()}")

                while True:
                    play_again = input("Do you want continue? (Y/N): ").upper()
                    
                    if play_again == 'N':
                        print("Thank you for playing the game. Goodbye.")
                        return
                    
                    elif play_again == 'Y':
                        target_number = random_number()
                        attempt = 0
                        break
                    
                    else:
                        print("Invalid input! Please try again")


        except ValueError:
            print("Invalid input! Try again.")


if __name__ == "__main__":
    start_game()
