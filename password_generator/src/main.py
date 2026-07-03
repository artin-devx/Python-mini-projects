from abc import ABC, abstractmethod
import secrets 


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
        return ''.join(str(secrets.randbelow(10)) for _ in range(self._length))


if __name__ == "__main__":
    generator = PinCode(length=5)
    pin = generator.generate()
    print(pin)
