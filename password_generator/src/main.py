from abc import ABC, abstractmethod
import secrets 
from string import ascii_letters, digits, punctuation


class PasswordGenerator(ABC):
    """
    Abstract base class for password generators.
    """
    @abstractmethod
    def generate(self) -> str:
        """
        Generate a password.
        """
        ...


class PinCode(PasswordGenerator):
    """
    Generate cryptographically secure numeric PIN codes.
    """
    def __init__(self, length: int = 4) -> None:
        """
        Initialize the PIN generator.

        :param length: Number of digits in the generated PIN.
        :raises ValueError: If ``length`` is less than 4.
        """
        if length < 4:
            raise ValueError("Pin length must be at least 4.")
        self._length = length

    def generate(self) -> str:
        """
        Generate a random PIN code.

        :return: The generated PIN code.
        """
        return ''.join(
            str(secrets.randbelow(10))
            for _ in range(self._length)
        )


class RandomPassword(PasswordGenerator):
    """
    Generate cryptographically secure random passwords.
    """
    def __init__(
            self,
            length: int = 4,
            include_numbers: bool = False,
            include_symbols: bool = False,
        ) -> None:
        """
        Initial a random password generator.

        :param length: Length of the password. Must be at least 4.
        :param include_numbers: Whether to include digits in the password.
        :param include_symbols: Whether to include punctuation symbols in the password.
        :raises ValueError: If ``length`` is less than 4.
        """
        self._chars = ascii_letters
        self._include_numbers = include_numbers
        self._include_symbols = include_symbols
        if length < 4:
            raise ValueError("Password length must be at least 4.")
        
        self._length = length

        if self._include_numbers:
            self._chars += digits
            
        if self._include_symbols:
            self._chars += punctuation

    def generate(self) -> str:    
        """
        Generate and return a random password.

        :return: A randomly generated password.
        """    
        while True:
            password = ''.join(
                secrets.choice(self._chars)
                for _ in range(self._length)
            )
            check_char = any(ch in ascii_letters for ch in password)
            check_number = (
                any(num in digits for num in password)
                if self._include_numbers else True
            )
            check_symbol = (
                any(symbol in punctuation for symbol in password)
                if self._include_symbols else True
            )
            check_all = all((
                check_char,
                check_number,
                check_symbol
            ))

            if check_all:
                return password
    

if __name__ == "__main__":
    pin_generator = PinCode(length=5)
    pin = pin_generator.generate()

    random_generator = RandomPassword(length=8, include_numbers=True, include_symbols=True)
    random_pass = random_generator.generate()
    print(pin, random_pass)
