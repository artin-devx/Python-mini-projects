import pytest
from string import punctuation, ascii_letters

from src.main import RandomPassword


def test_generate_returns_defualt_password():
    password = RandomPassword().generate()
    assert len(password) == 6
    assert password.isalpha()

def test_raises_value_error_for_length_less_than_6():
    with pytest.raises(ValueError):
        password = RandomPassword(length=4)

def test_generate_return_all_requested_features():
    password = RandomPassword(
        length=10,
        include_numbers=False,
        include_symbols=True
    ).generate()
    assert any(char in ascii_letters for char in password)
    assert any(num.isdigit() for num in password)
    assert any(symbol in punctuation for symbol in password)
    