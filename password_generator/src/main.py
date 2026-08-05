from abc import ABC, abstractmethod
import secrets 
import socket
from string import ascii_letters, digits, punctuation

import nltk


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


class PinGenerator(PasswordGenerator):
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
            length: int = 6,
            include_numbers: bool = False,
            include_symbols: bool = False,
        ) -> None:
        """
        Initial a random password generator.

        :param length: Length of the password. Must be at least 6.
        :param include_numbers: Whether to include digits in the password.
        :param include_symbols: Whether to include punctuation symbols in the password.
        :raises ValueError: If ``length`` is less than 6.
        """
        self._chars = ascii_letters
        self._include_numbers = include_numbers
        self._include_symbols = include_symbols
        if length < 6:
            raise ValueError("Password length must be at least 6.")
        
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
    

class MemorablePasswordGenerator(PasswordGenerator):
    def __init__(
            self,
            words_number: int = 3,
            random_case: bool = False,
            separator: str = '-',
            vocabulary: list[str] | None = None
        ) -> None:
        """
        Initialize a memorable password generator.

        :param words_number: Number of words in the generated password.
        :param random_caps: Randomly capitalize characters in each word.
        :param separator: String used to separate the words.
        :param vocabulary: Custom vocabulary to generate passwords from.

        :raises ValueError:
            If ``words_number`` is less than 3 or the custom vocabulary
            contains fewer words than requested.
        """
        if words_number < 3:
            raise ValueError("number of words must be at least 3.")

        self._words_number = words_number

        if vocabulary is not None:
            if len(vocabulary) < self._words_number:
                raise ValueError(
                    f"number of words must be at least {self._words_number}."
                )
            self._vocabulary = vocabulary

        else:
            self._vocabulary = load_default_vocabulary()            

        self._random_case = random_case
        self._separator = separator

    def generate(self) -> str:
        """
        Generate a memorable password.

        :return: The generated password.
        """
        selected_words = secrets.SystemRandom().sample(
            population=self._vocabulary,
            k=self._words_number
        )

        if self._random_case:
            return self._separator.join(
                self.apply_random_case(selected_words=selected_words)
            )
        else:
            return self._separator.join([word.lower() for word in selected_words])
        
    def apply_random_case(self, selected_words: list[str]) -> list[str]:
        """
        Randomly convert each character of every word to upper or lower case.

        :param selected_words: Words to modify.

        :return: A new list containing the modified words.
        """
        modified_words = selected_words.copy()
        for index, word in enumerate(modified_words):
            new_word = ""
            for char in word:
                if secrets.choice((True, False)):
                    new_word += char.upper()
                else:
                    new_word += char.lower()
            modified_words[index] = new_word
        return modified_words


def has_internet_connection(
        host: str = "8.8.8.8",
        port: int = 53,
        timeout: float = 3.0
    ) -> bool:
    """
    Check whether an internet connection is available.

    :param host: Host used to test connectivity.
    :param port: Port used to test connectivity.
    :param timeout: Timeout in seconds.

    :return: ``True`` if a connection can be established, otherwise ``False``.
    """
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ).connect((host, port))
        return True

    except OSError:
        return False

def load_default_vocabulary(max_retries: int = 2) -> list[str]:
    """
    Load the default NLTK words corpus.

    If the corpus is not installed, it will be downloaded automatically.

    :param max_retries: Maximum number of download attempts.

    :return: A list of words from the default vocabulary.

    :raises RuntimeError:
        If there is no internet connection or the corpus cannot be downloaded.
    """
    attempts = 0
    while attempts < max_retries:
        try:
            nltk.data.find("corpora/words")
            return nltk.corpus.words.words()

        except LookupError:
            if not has_internet_connection():
                raise RuntimeError(
                    "Could not verify an internet connection; the default vocabulary "
                    "requires downloading data from nltk."
                )

            attempts += 1
            try:
                nltk.download("words")

            except Exception as exc:
                if attempts >= max_retries:
                    raise RuntimeError(
                        (
                            "Could not download the default vocabulary. "
                            "Check your internet connection or file permissions."
                        )
                    ) from exc

    raise RuntimeError(
        (
            "Default vocabulary could not be found"
            " or downloaded after several attempts."
        )
    )

if __name__ == "__main__":
    pin_generator = PinGenerator(length=5)
    pin = pin_generator.generate()

    random_generator = RandomPassword(
        length=8,
        include_numbers=True,
        include_symbols=True
    )
    random_pass = random_generator.generate()

    memorable_generator = MemorablePasswordGenerator(
        words_number=5,
        random_case=True,
        separator='_'
    )
    memorable_pass = memorable_generator.generate()
    print(f"PIN: {pin}")
    print(f"Random password: {random_pass}")
    print(f"Memorable password: {memorable_pass}")
