import random
from enum import Enum


class Result(Enum):
    EQUAL = 1
    TOO_LOW = 2
    TOO_HIGH = 3


def random_number(start: int = 0, stop: int = 100) -> int:
    """
    Choose a random number between start and stop.
    """
    return random.randint(start, stop)


def check_nummber(user_guess: int, computer_number: int) -> Result:
    """
    Check the number to clarify the situation.
    """
    if user_guess == computer_number:
        return Result.EQUAL
    elif user_guess < computer_number:
        return Result.TOO_LOW
    else:
        return Result.TOO_HIGH
    
if __name__ == "__main__":
    computer_number = random_number()
    user_guess = int(input("Enter a number between 0 to 100: "))
    result = check_nummber(user_guess=user_guess, computer_number=computer_number)
    
    if result == Result.TOO_LOW:
        print("Your guess is too low.")
    elif result == Result.TOO_HIGH:
        print("Your guess is too high.")
    else:
        print("Congratulation. You won!")
