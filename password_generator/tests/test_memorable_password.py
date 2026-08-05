import pytest

from src.main import MemorablePasswordGenerator

def test_generate_returns_default_password():
    password = MemorablePasswordGenerator().generate()
    assert len(password.split('-')) == 3
    assert password.count('-') == 2
    assert all(word.islower() for word in password.split('-')) 

def test_raises_value_error_for_words_number_less_than_3():
    with pytest.raises(ValueError):
        MemorablePasswordGenerator(words_number=2)

def test_generate_return_all_requested_features():
    password = MemorablePasswordGenerator(
        words_number=4,
        random_case=True,
        separator='#',
        vocabulary=["wood", "apple", "uncle", "sunday"]
    ).generate()
    
    assert len(password.split('#')) == 4
    assert all(
        (
            any(letter.islower() for letter in password),
            any(letter.isupper() for letter in password)
        )
    )
    assert '#' in password
    assert all(
        word in password.lower()
        for word in ["wood", "apple", "uncle", "sunday"]
    ) 
